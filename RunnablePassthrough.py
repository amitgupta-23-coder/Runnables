from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough , RunnableParallel

model = ChatGroq(model="openai/gpt-oss-120b")

parser = StrOutputParser()

code_prompt = ChatPromptTemplate.from_messages([
    ("system" , "you are a code generator"),
    ("human", "{topic}")
])

explain_prompt = ChatPromptTemplate.from_messages([
    ("system" , "you are a helpul ai assistant to explain code in simple terms"),
    ("human" , "exlain the following code in siple words:\n{code}")
])


seq = code_prompt | model | parser

seq2 = RunnableParallel({
    "code" : RunnablePassthrough(),
    "explanation" : explain_prompt | model | parser
})

chain = seq | seq2

result = chain.invoke({"topic" : "please write a code of palindrome in python"})

print(result['code'])
print(result['explanation'])