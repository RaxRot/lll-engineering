from langchain_core.runnables import RunnableLambda

multiply_by_three=RunnableLambda(lambda x: x*3)
plus_ten=RunnableLambda(lambda x: x+10)

parallel={
    "multiply_by_three":multiply_by_three,
    "plus_ten":plus_ten
}| RunnableLambda(lambda x: x["multiply_by_three"]+x["plus_ten"])
print(parallel.invoke(5))