from langchain_core.runnables import RunnableLambda

upper=RunnableLambda(lambda x: x.upper())
reverse=RunnableLambda(lambda x: x[::-1])

parallel={
    "upper":upper,
    "reverse":reverse
}|RunnableLambda(lambda x: x["upper"] +" | " + x["reverse"])
print(parallel.invoke("Python"))