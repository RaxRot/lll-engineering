from langchain_core.runnables import RunnableLambda

multiply_by_four=RunnableLambda(lambda x: x*4)
plus_twenty=RunnableLambda(lambda x: x+20)

parallel={
    "multiply_by_four":multiply_by_four,
    "plus_twenty":plus_twenty
}| RunnableLambda(lambda x: x)
print(parallel.invoke(5))