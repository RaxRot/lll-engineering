from langchain_core.runnables import RunnableLambda


runnable_plus_sto=RunnableLambda(lambda x: x+100)
print(runnable_plus_sto.batch([1,2,3]))