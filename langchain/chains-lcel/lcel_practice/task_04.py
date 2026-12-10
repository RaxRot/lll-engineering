from langchain_core.runnables import RunnableLambda, RunnableParallel

multiply_by_three_runnable=RunnableLambda(lambda x: x*3)
plus_seven=RunnableLambda(lambda x: x+7)

parallel_runnable=RunnableParallel({
    "multiply_by_three":multiply_by_three_runnable,
    "plus_seven":plus_seven
})
print(parallel_runnable.invoke(4))