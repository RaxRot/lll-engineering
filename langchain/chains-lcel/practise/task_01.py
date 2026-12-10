from langchain_core.runnables import RunnableLambda

def add_ten(number):
    return number+10

runnable_add_ten=RunnableLambda(add_ten)
print(runnable_add_ten.invoke(7))