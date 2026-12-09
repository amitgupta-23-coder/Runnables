from dotenv import load_dotenv
load_dotenv()
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

search_tool = TavilySearchResults(max_result = 5)

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt = ChatPromptTemplate.from_template("""
you are a helpul ai assistant

summarize the following mews into clear bullets points
{news}
""")


chain = prompt | llm | StrOutputParser()

news_result = search_tool.run("latets ai news of november 2027")

result = chain.invoke({
    "news" : news_result
})

print(result)


# print(search_tool.description)
# print(search_tool.name)
# print(search_tool.args)