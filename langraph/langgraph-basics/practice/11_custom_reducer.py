from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END

def custom_add(current:int,new:int):
    print(current)
    print(new)
    return current+new

class CounterState(TypedDict):
    count:Annotated[int,custom_add]

graph = StateGraph(CounterState)


def node_a(state: CounterState):
    return {"count": 5}

graph.add_node("node_a", node_a)
graph.add_edge(START, "node_a")
graph.add_edge("node_a", END)

agent = graph.compile()

initial_state = {"count": 10}
final_state = agent.invoke(initial_state)
print("Final state:", final_state)