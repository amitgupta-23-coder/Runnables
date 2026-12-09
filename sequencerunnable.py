# from dotenv import load_dotenv
# load_dotenv()
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# prompt = ChatPromptTemplate.from_template(
#     "explain{topic} in simple words"
# )

# model = ChatGroq(model="openai/gpt-oss-120b")

# parser = StrOutputParser()

# format_prompt = prompt.format_messages(topic = "machine learning")

# response = model.invoke(format_prompt)
# final_prompt= parser.parse(response.content)

# print(final_prompt)




#USING RUNNABLES

from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_template(
    "explain{topic} in simple words"
)

model = ChatGroq(model="openai/gpt-oss-120b")

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke("machine learning")
print(result)