from langchain_core.runnables import RunnableLambda

runnable_plus_ten=RunnableLambda(lambda x: x+10)
print(runnable_plus_ten.invoke(5))