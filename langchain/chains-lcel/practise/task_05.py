from langchain_core.runnables import RunnableLambda

runnable_pow=RunnableLambda(lambda x: x**2)
print(runnable_pow.batch([2, 3, 4, 5]))