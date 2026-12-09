import os
import requests
from dotenv import load_dotenv

load_dotenv()
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain_core.messages import HumanMessage , ToolMessage
from tavily import TavilyClient
from rich import print
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call

#now lets make some tool
@tool
def get_weather(city : str) ->str:
    """Get current weather of city"""

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    # print("DEBUG: ", data)

    if str(data.get("cod")) != "200":
        return f"Error: {data.get('message', 'Could not fetch weather')}"


    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"weather in {city}: {desc} , {temp}C"

# print(get_weather.invoke("indore"))


#Tavily news tool

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_news(city: str) ->str:
    """Get the latest news of city"""

    response = tavily_client.search(
        query=f"latest news in {city}",
        search_depth="basic",
        max_results=3
    )

    results = response.get("results", [])

    if not results:
        return f"no news find for {city}"
    
    news_list = []

    for r in results:
        title = r.get("title" , "No title")
        url = r.get("url" ,"")
        snippet = r.get("content" , "")

        news_list.append(
            f"-{title}\n {url}\n {snippet[:100]}..."
        )

    return f"latest news in {city}:\n\n" + "\n\n".join(news_list)

# print(get_news.invoke("indore"))



llm = ChatGroq(model="openai/gpt-oss-120b")


@wrap_tool_call

def human_approval(request , handler):
    """ask for human approval before excuting the tool"""
    tool_name = request.tool_call["name"]
    confirm = input(f"agent want to call '{tool_name}'.Approve?(yes/no) : ")

    if confirm.lower() != "yes":
        return ToolMessage(
            content="Tool call denied by user",
            tool_call_id=request.tool_call["id"]
        )
    return handler(request)


agent = create_agent(
    llm,
    tools = [get_weather , get_news],
    system_prompt = """
You are a helpful city assistant.

Rules:
1. Use get_weather for current weather information.
2. Use get_news for the latest news.
3. Never generate fake or guessed live information.
4. If a tool call is denied, clearly tell the user
   that the requested information could not be retrieved.
5. Do not answer live weather or news questions using
   your internal knowledge.
""",
    middleware = [human_approval]
)

print("city agent | type 'exit' to quit")

while True:
    user_input = input("you: ")

    if user_input.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    result = agent.invoke({
        "messages": messages
    })

    messages = result["messages"]

    print("bot:", messages[-1].content)