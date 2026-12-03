import asyncio
from langchain_core.runnables import RunnableLambda

async def main():
    runnable_plus_ten=RunnableLambda(lambda x: x+10)
    print(await runnable_plus_ten.ainvoke(5))

asyncio.run(main())