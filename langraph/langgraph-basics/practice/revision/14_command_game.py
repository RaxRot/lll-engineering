from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class GameState(TypedDict):
    player:str
    player_power:int
    monster_power:int
    experience:Annotated[int,add]
    status:str

def check_battle(state:GameState):
    will_win=state["player_power"]>state["monster_power"]
    if will_win:
        return Command(
            update={"status":"Player wins"},
            goto="win_battle"
        )
    else:
        return Command(
            update={"status":"Monster wins"},
            goto="lose_battle"
        )

def win_battle(state:GameState):
    return {
        "experience":10
    }
def lose_battle(state:GameState):
    return {
        "experience":-10
    }

graph=StateGraph(GameState)
graph.add_node("check_battle", check_battle)
graph.add_node("win_battle", win_battle)
graph.add_node("lose_battle", lose_battle)

graph.add_edge(START, "check_battle")
graph.add_edge("win_battle",END)
graph.add_edge("lose_battle",END)

agent=graph.compile()

initial_state={
    "player":"Player",
    "player_power":10,
    "monster_power":5,
    "experience":0,
    "status":"Battle"
}
final_state=agent.invoke(initial_state)
print(final_state)