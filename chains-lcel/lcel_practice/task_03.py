from langchain_core.runnables import RunnableLambda

runnable1=RunnableLambda(lambda x: x+4)
runnable2=RunnableLambda(lambda x: x*5)
runnable3=RunnableLambda(lambda x: x-10)

chain=runnable1 | runnable2 | runnable3
print(chain.invoke(2))
