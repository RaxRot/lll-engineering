from langchain_core.runnables import RunnableLambda,RunnableSequence

runnable1=RunnableLambda(lambda x: x+5)
runnable2=RunnableLambda(lambda x: x*2)

print("---Using runnable sequence---")
sequence_1=RunnableSequence(runnable1,runnable2)
result1=sequence_1.invoke(3)
print(result1)

print("---Using pipe()---")
sequence_2= runnable1.pipe(runnable2)
result2=sequence_2.invoke(3)
print(result2)

print("---Using LCEL---")
sequence_3=runnable1 | runnable2
result3=sequence_3.invoke(3)
print(result3)