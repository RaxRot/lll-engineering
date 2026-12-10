from langchain_core.runnables import RunnableLambda, RunnableConfig
from langchain_core.tracers.schemas import Run

multiply_by_ten=RunnableLambda(lambda x: x*10)

def my_listener(run: Run):
    print(f"Name {run.name}")
    print(f"Tags {run.tags}")

with_listener=multiply_by_ten.with_listeners(on_start=my_listener)

config=RunnableConfig(run_name="MathPractice",tags=["practice", "math"])

result=with_listener.invoke(5,config=config)
print(result)