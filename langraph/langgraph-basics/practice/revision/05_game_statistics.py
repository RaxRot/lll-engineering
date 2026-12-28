from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END

class UserState(TypedDict):
    name:str
    score:Annotated[int,add]
    logs:Annotated[list[str],add]

def level_1(state:UserState):
    return {
        "score":10,
        "logs":["Level 1 completed"]
    }
def level_2(state:UserState):
    return {
        "score":20,
        "logs":["Level 2 completed"]
    }

graph=StateGraph(UserState)
graph.add_node("level_1",level_1)
graph.add_node("level_2",level_2)
graph.add_edge(START,"level_1")
graph.add_edge("level_1","level_2")
graph.add_edge("level_2",END)
agent=graph.compile()
final_state=agent.invoke({"name":"John","score":0,"logs":[]})
print(final_state)