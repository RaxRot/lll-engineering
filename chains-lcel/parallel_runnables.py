from langchain_core.runnables import RunnableLambda,RunnableParallel

runnable1=RunnableLambda(lambda x: str(x).upper())
runnable2=RunnableLambda(lambda x: str(x).lower())

#Passing a dictionary
parallel_1=RunnableParallel({
    "uppercase":runnable1,
    "lowercase":runnable2
})

result1=parallel_1.invoke("Wonder Woman")
print(result1)
print(result1["uppercase"])
print(result1["lowercase"])

print("-"*30)

#Keyword
parallel_2=RunnableParallel(first=runnable1,second=runnable2)
result2=parallel_2.invoke("Wonder Woman")
print(result2)
print(result2["first"])
print(result2["second"])

print("-"*30)

#LCEL
parallel_3 = {
    "uppercase": runnable1,
    "lowercase": runnable2
} | RunnableLambda(lambda x: x)
print(parallel_3.invoke("Wonder Woman"))