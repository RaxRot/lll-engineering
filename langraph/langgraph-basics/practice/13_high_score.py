from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END

def keep_best(current:int,new:int):
    return max(current,new)

class ScoreState(TypedDict):
    score:Annotated[int,keep_best]

def node_1(state:ScoreState):
    return {"score":80}

def node_2(state:ScoreState):
    return {"score":100}

graph=StateGraph(ScoreState)
graph.add_node("node_1",node_1)
graph.add_node("node_2",node_2)
graph.add_edge(START,"node_1")
graph.add_edge("node_1","node_2")
graph.add_edge("node_2",END)

agent=graph.compile()
final_state=agent.invoke({"score":50})
print(final_state)
