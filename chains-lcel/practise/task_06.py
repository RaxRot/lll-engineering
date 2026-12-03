from langchain_core.runnables import RunnableLambda

runnable_reverse_word=RunnableLambda(lambda x: x[::-1])
print(runnable_reverse_word.batch(["hello", "python", "langchain"]))