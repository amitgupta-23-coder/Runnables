from langchain.tools import tool

@tool
def get_greeting(name:str) ->str:
    """genereate a greeting message for a user"""

    return f"hello {name}, welcome to ai world"

result = get_greeting.invoke({"name" : "amit gupta"})
print(result)

print(get_greeting.name)
print(get_greeting.description)
print(get_greeting.args)