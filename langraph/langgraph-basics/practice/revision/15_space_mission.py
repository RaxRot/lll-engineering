from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class MissionState(TypedDict):
    spaceship:str
    fuel:int
    required_fuel:int
    status:str
    logs:Annotated[list[str],add]

def check_fuel(state:MissionState):
    can_fly=state["fuel"]>=state["required_fuel"]
    if can_fly:
        return Command(
            update={"status":["Can Fly"]},
            goto="fly"
        )
    else:
        return Command(
            update={"status":["Cannot Fly"]},
            goto="wait"
        )

def fly(state:MissionState):
    remaining_fuel=state["fuel"]-state["required_fuel"]
    return {
        "fuel":remaining_fuel,
        "logs":["Flying"]
    }
def wait(state:MissionState):
    return {
        "logs":["Waiting"]
    }
graph=StateGraph(MissionState)
graph.add_node(check_fuel)
graph.add_node(fly)
graph.add_node(wait)
graph.add_edge(START,"check_fuel")
graph.add_edge("fly",END)
graph.add_edge("wait",END)
agent=graph.compile()

initial_state={
    "spaceship":"SpaceX",
    "fuel":100,
    "required_fuel":50,
}
final_state=agent.invoke(initial_state)
print(final_state)
