from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnableLambda

model = ChatGroq(model="openai/gpt-oss-120b")

parser = StrOutputParser()

short_prompt = ChatPromptTemplate.from_template(
    "explain {topic} in 1-2 lines"
)

deatailed_prompt = ChatPromptTemplate.from_template(
    "explain {topic} in detail"
)

#for a common topic

# topic = "machinr learning"

# chain = RunnableParallel({
#     "short" : short_prompt | model | parser,
#     "detailed" : deatailed_prompt | model | parser
# })

# result = chain.invoke({"topic" : topic})

# print(result['short'])
# print(result['detailed'])


# for different topic

chain = RunnableParallel({
    "short" : RunnableLambda(lambda x : x['short']) | short_prompt | model | parser,
    "detailed" : RunnableLambda(lambda x : x['detailed']) | deatailed_prompt | model | parser
})


result = chain.invoke({
    "short" : {"topic" : "machine learning"},
    "detailed" : {"topic" : "deep learning"}
})

print(result['short'])
print(result['detailed'])