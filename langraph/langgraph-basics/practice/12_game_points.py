from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END

def add_points(current:int,new:int):
    return current+new

class GameState(TypedDict):
    player:str
    points:Annotated[int,add_points]

graph = StateGraph(GameState)

def win_battle(state:GameState):
    return {
        "points":50
    }

def complete_quest(state:GameState):
    return {
        "points":100
    }

graph.add_node("win_battle",win_battle)
graph.add_node("complete_quest",complete_quest)
graph.add_edge(START,"win_battle")
graph.add_edge("win_battle","complete_quest")
graph.add_edge("complete_quest",END)

initial_state = {
    "player": "John",
    "points": 10
}

agent=graph.compile()
final_state=agent.invoke(initial_state)
print(final_state)