from langchain_core.runnables import RunnableLambda

runnable_lambda=RunnableLambda(lambda x: x*7)
result=runnable_lambda.batch([2, 4, 6])
print(result)