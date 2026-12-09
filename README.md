# LangChain Runnables & AI Agents

A hands-on project exploring **LangChain Runnables, LCEL (LangChain Expression Language), Tool Calling, and AI Agents** using Python and Groq LLMs.

This project demonstrates how to build LLM-powered workflows, connect external tools, execute parallel tasks, and create AI agents capable of interacting with external information.

## 🚀 Features

- **RunnableSequence:** Build sequential LLM workflows using LCEL.
- **RunnableParallel:** Execute multiple tasks simultaneously.
- **RunnablePassthrough:** Pass input data through a runnable pipeline without modification.
- **Tool Creation:** Create custom tools using LangChain's `@tool` decorator.
- **Tool Calling:** Allow LLMs to select and invoke tools based on user queries.
- **Manual Agent Implementation:** Understand the internal tool-calling loop using messages and tool responses.
- **ReAct Agents:** Build agents that reason, select tools, observe results, and generate responses.
- **Web Search:** Integrate Tavily Search to retrieve information from the web.
- **Weather Tool:** Fetch real-time weather information using the OpenWeather API.
- **News Summarization:** Retrieve and summarize news articles.
- **Streamlit UI:** Interactive interface for working with AI agents.

## 🛠️ Tech Stack

- Python
- LangChain
- LangChain Core
- Groq LLM (GPT-OSS 120B)
- LCEL (LangChain Expression Language)
- Streamlit
- Tavily Search API
- OpenWeather API
- BeautifulSoup
- Requests
- uv

## 📂 Project Structure

```text
Runnables/
│
├── .github/
├── Agent.py
├── AgentManualy.py
├── ParallelRunnable.py
├── RunnablePassthrough.py
├── app.py
├── newsSummarizer.py
├── owntool.py
├── sequencerunnable.py
├── toolcalling.py
├── langchain-runnables/
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd Runnables
```

### 2. Create a virtual environment

Using uv:

```bash
uv venv
```

### 3. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

Install the required packages:

```bash
uv add langchain langchain-core langchain-groq streamlit python-dotenv requests beautifulsoup4 tavily-python
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

Never upload your `.env` file or expose API keys on GitHub.

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

## 🧠 Key Learning Outcomes

Through this project, I explored:

- Understanding LangChain's Runnable architecture.
- Building composable LLM pipelines using LCEL.
- Understanding sequential and parallel execution.
- Creating custom tools for LLMs.
- Understanding how LLMs interact with external tools.
- Implementing tool-calling loops manually.
- Building ReAct-based AI agents.
- Integrating external APIs into AI applications.
- Developing interactive LLM applications using Streamlit.

## 🎯 Project Objective

The main objective of this project is to develop a strong practical understanding of LangChain's Runnable architecture and AI agents, building a foundation for more advanced **Generative AI and Multi-Agent Systems**.

---

**Author:** Amit Gupta

**GitHub:** [amitgupta-23-coder](https://github.com/amitgupta-23-coder)

**LinkedIn:** [amit-gupta-821202376](https://www.linkedin.com/in/amit-gupta-821202376/)
