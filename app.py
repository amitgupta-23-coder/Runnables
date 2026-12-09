import os
import time
import threading
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain_core.messages import ToolMessage
from tavily import TavilyClient
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call

st.set_page_config(page_title="City Assistant", page_icon="🏙️", layout="centered")


# ───────────────────────── Tools (unchanged) ─────────────────────────
@tool
def get_weather(city: str) -> str:
    """Get current weather of city"""

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if str(data.get("cod")) != "200":
        return f"Error: {data.get('message', 'Could not fetch weather')}"

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"weather in {city}: {desc} , {temp}C"


tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def get_news(city: str) -> str:
    """Get the latest news of city"""

    response = tavily_client.search(
        query=f"latest news in {city}",
        search_depth="basic",
        max_results=3,
    )

    results = response.get("results", [])

    if not results:
        return f"no news find for {city}"

    news_list = []

    for r in results:
        title = r.get("title", "No title")
        url = r.get("url", "")
        snippet = r.get("content", "")

        news_list.append(f"-{title}\n {url}\n {snippet[:100]}...")

    return f"latest news in {city}:\n\n" + "\n\n".join(news_list)


SYSTEM_PROMPT = """
You are a helpful city assistant.

Rules:
1. Use get_weather for current weather information.
2. Use get_news for the latest news.
3. Never generate fake or guessed live information.
4. If a tool call is denied, clearly tell the user
   that the requested information could not be retrieved.
5. Do not answer live weather or news questions using
   your internal knowledge.
"""


@st.cache_resource
def get_llm():
    return ChatGroq(model="openai/gpt-oss-120b")


# ─────────────── Approval gate (replaces the terminal input()) ───────────────
class ApprovalGate:
    """The agent thread waits here until the user clicks Approve or Deny."""

    def __init__(self):
        self.lock = threading.Lock()   # handles one tool request at a time
        self.event = threading.Event()
        self.pending = None            # {"name": ..., "args": ...}
        self.approved = False
        self.log = []                  # [(tool_name, args, approved)]

    def ask(self, name, args):
        with self.lock:
            self.event.clear()
            self.pending = {"name": name, "args": args}
            self.event.wait()
            self.log.append((name, args, self.approved))
            return self.approved

    def resolve(self, approved: bool):
        if self.pending is None:
            return
        self.approved = approved
        self.pending = None
        self.event.set()


def build_agent(gate: ApprovalGate):
    @wrap_tool_call
    def human_approval(request, handler):
        """ask for human approval before executing the tool"""
        tool_name = request.tool_call["name"]
        args = request.tool_call.get("args", {})

        if not gate.ask(tool_name, args):
            return ToolMessage(
                content="Tool call denied by user",
                tool_call_id=request.tool_call["id"],
            )
        return handler(request)

    return create_agent(
        get_llm(),
        tools=[get_weather, get_news],
        system_prompt=SYSTEM_PROMPT,
        middleware=[human_approval],
    )


def run_agent(agent, history, text, box):
    try:
        messages = list(history) + [{"role": "user", "content": text}]
        result = agent.invoke({"messages": messages})
        box["messages"] = result["messages"]
        box["reply"] = result["messages"][-1].content
    except Exception as e:
        box["error"] = str(e)
    box["done"] = True


# ───────────────────────── Session state ─────────────────────────
if "gate" not in st.session_state:
    gate = ApprovalGate()
    st.session_state.gate = gate
    st.session_state.agent = build_agent(gate)
    st.session_state.messages = []        # what is shown in the chat
    st.session_state.agent_messages = []  # full history sent to the agent (memory)
    st.session_state.run = None

gate: ApprovalGate = st.session_state.gate
run = st.session_state.run

TOOL_LABELS = {"get_weather": "Weather lookup", "get_news": "News search"}


def render_tool_log(entries):
    for name, args, ok in entries:
        label = TOOL_LABELS.get(name, name)
        detail = ", ".join(f"{k}: {v}" for k, v in args.items())
        icon = "✅" if ok else "🚫"
        status = "approved" if ok else "denied"
        st.caption(f"{icon} {label} ({detail}) – {status}")


# ───────────────────────── Sidebar ─────────────────────────
with st.sidebar:
    st.header("City Assistant")
    st.write(
        "Ask about the weather or latest news in any city. "
        "Before the assistant uses a tool, you decide whether it can."
    )
    if st.button("Clear chat", use_container_width=True, disabled=run is not None):
        st.session_state.messages = []
        st.session_state.agent_messages = []
        st.rerun()

# ───────────────────────── Main page ─────────────────────────
st.title("🏙️ City Assistant")

if not st.session_state.messages and run is None:
    st.info("Try: “What's the weather in Indore?” or “Latest news in Ahmedabad”")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg.get("tools"):
            render_tool_log(msg["tools"])
        st.markdown(msg["content"])

# ─────────── Active run: approval card / waiting / finish ───────────
if run is not None:
    with st.chat_message("assistant"):
        pending = gate.pending

        if pending:
            name = pending["name"]
            st.markdown(f"**The assistant wants to use _{TOOL_LABELS.get(name, name)}_**")
            st.json(pending["args"], expanded=True)
            c1, c2 = st.columns(2)
            if c1.button("✅ Approve", use_container_width=True, type="primary"):
                gate.resolve(True)
                st.rerun()
            if c2.button("🚫 Deny", use_container_width=True):
                gate.resolve(False)
                st.rerun()

        elif run.get("done"):
            content = run.get("reply") or f"Something went wrong: {run.get('error')}"
            if "messages" in run:
                st.session_state.agent_messages = run["messages"]
            st.session_state.messages.append(
                {"role": "assistant", "content": content, "tools": list(gate.log)}
            )
            st.session_state.run = None
            st.rerun()

        else:
            render_tool_log(gate.log)
            st.caption("Thinking…")
            time.sleep(0.4)
            st.rerun()

# ───────────────────────── Chat input ─────────────────────────
prompt = st.chat_input(
    "Ask about weather or news…",
    disabled=st.session_state.run is not None,
)

if prompt:
    gate.log.clear()
    st.session_state.messages.append({"role": "user", "content": prompt})
    box = {}
    st.session_state.run = box
    threading.Thread(
        target=run_agent,
        args=(st.session_state.agent, st.session_state.agent_messages, prompt, box),
        daemon=True,
    ).start()
    st.rerun()