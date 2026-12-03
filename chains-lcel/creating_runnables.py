import asyncio

from langchain_openai import ChatOpenAI

from langchain_core.runnables import RunnableLambda

from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

# Demo 1 Lambda to Runnable

runnable_multiply = RunnableLambda(lambda x: x * 2)
result=runnable_multiply.invoke(2)
print(result)

batch_result=runnable_multiply.batch([1,2,3,4,5])
print(batch_result)

# Demo 2 Regular functions to Runnable

def reverse_text_function(text):
    return text[::-1]

reverse_text_runnable=RunnableLambda(reverse_text_function)

text_invoke_result=reverse_text_runnable.invoke("Hello")
print(text_invoke_result)

text_batch_result=reverse_text_runnable.batch(["Hello", "World"])
print(text_batch_result)

async def run_asynchronously():
    aresult = await reverse_text_function.ainvoke("Hello")


asyncio.run(run_asynchronously())


