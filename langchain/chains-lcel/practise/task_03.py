from langchain_core.runnables import RunnableLambda

def multiply_by_three(number):
    return number*3

runnable_multiply_by_three=RunnableLambda(multiply_by_three)
print(runnable_multiply_by_three.batch([2, 4, 6, 8]))