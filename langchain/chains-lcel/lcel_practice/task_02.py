from langchain_core.runnables import RunnableLambda

runnable1=RunnableLambda(lambda x: x+10)
runnable2=RunnableLambda(lambda x: x*3)

chain= runnable1 | runnable2
print(chain.invoke(5))
