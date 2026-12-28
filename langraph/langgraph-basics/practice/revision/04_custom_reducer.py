from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END

def add_experience(old:int,new:int):
    return old+new

class PlayerState(TypedDict):
    name:str
    score:Annotated[int,add_experience]

def complete_quest(state:PlayerState):
    return {
        "score":50
    }
def win_battle(state:PlayerState):
    return {
        "score":100
    }

graph=StateGraph(PlayerState)
graph.add_node("complete_quest",complete_quest)
graph.add_node("win_battle",win_battle)
graph.add_edge(START,"complete_quest")
graph.add_edge("complete_quest","win_battle")
graph.add_edge("win_battle",END)

initial_state={
    "name":"John",
    "score":20
}
agent=graph.compile()
final_state=agent.invoke(initial_state)
print(final_state)
