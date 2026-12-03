from langchain_core.runnables import RunnableLambda, RunnableConfig
from langchain_core.tracers.schemas import Run

plus_twenty=RunnableLambda(lambda x: x+20)

def my_listener(run: Run):
    print(f"Name {run.name}")
    print(f"Tags {run.tags}")
    print(f"Metadata {run.metadata}")

with_listener=plus_twenty.with_listeners(on_start=my_listener)

config=RunnableConfig(
run_name="MetadataDemo",
tags=["learning", "config"],
metadata={"source": "practice", "lesson": "RunnableConfig"}
)

result=with_listener.invoke(10,config=config)
print(result)