from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class OverallState(TypedDict):
   countries:list[str]
   results:Annotated[list[str],add]

class WorkerState(TypedDict):
    country:str

def research_country(state:WorkerState):
    country=state["country"]
    return {
        "results":[f"Research results for {country}"]
    }

def distribute_tasks(state:OverallState):
    countries=state["countries"]
    tasks=[]
    for country in countries:
        tasks.append(Send("research_country",{"country":country}))
    return tasks

builder=StateGraph(OverallState)
builder.add_node(research_country)
builder.add_conditional_edges(START, distribute_tasks)
builder.add_edge("research_country",END)

agent=builder.compile()

final_state=agent.invoke({"countries":["USA","Canada","Mexico"]})
print(final_state)