from langgraph.graph import StateGraph, START, END
from langgraph.types import Send
from typing import TypedDict, Annotated
from operator import add

class CarState(TypedDict):
    cars:list[str]
    results: Annotated[list[str], add]

class WorkerState(TypedDict):
    car: str

def research_car(state: WorkerState):
    car=state["car"]
    return {
        "results": [f"Research results for {car}"]
    }

def distribute_tasks(state: CarState):
    cars = state["cars"]
    tasks = []

    for car in cars:
        tasks.append(Send("research_car", {"car": car}))

    return tasks

builder = StateGraph(CarState)
builder.add_node("research_car", research_car)

builder.add_conditional_edges(START, distribute_tasks)
builder.add_edge("research_car", END)

agent = builder.compile()

initial_state = {
    "cars": ["Ford", "BMW", "Toyota"]
}
final_state = agent.invoke(initial_state)
print(final_state)