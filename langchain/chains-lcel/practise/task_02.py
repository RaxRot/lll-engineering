from langchain_core.runnables import RunnableLambda

def make_uppercase(text):
    return text.upper()

runnable_make_uppercase=RunnableLambda(make_uppercase)
print(runnable_make_uppercase.invoke("hello"))
