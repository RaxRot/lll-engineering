from langchain_core.runnables import RunnableLambda

parallel=({
    "multiply_by_three":RunnableLambda(lambda x: x*3),
    "plus_five":RunnableLambda(lambda x: x+5)
}|RunnableLambda(lambda x: x["multiply_by_three"]+x["plus_five"])
          |{
    "square":lambda x: x**2,
    "minus_ten":lambda x: x-10
})
print(parallel.invoke(2))