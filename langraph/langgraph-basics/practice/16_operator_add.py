from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from operator import add

class CounterState(TypedDict):
    count:Annotated[list[int],add]

def node_a(state:CounterState):
    return {"count":[5]}

def node_b(state:CounterState):
    return {"count":[10]}

graph=StateGraph(CounterState)
graph.add_node("node_a",node_a)
graph.add_node("node_b",node_b)
graph.add_edge(START,"node_a")
graph.add_edge("node_a","node_b")
graph.add_edge("node_b",END)

agent=graph.compile()
final_state=agent.invoke({"count":[1]})
print(final_state)