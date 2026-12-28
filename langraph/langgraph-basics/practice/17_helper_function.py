from typing import TypedDict, Annotated, Callable
from langgraph.graph import StateGraph, START, END
from operator import add

class CounterState(TypedDict):
    count:Annotated[int,add]

def increase_count(state:CounterState):
    return {
        "count":5
    }

def run_example(name: str,state_schema: type,node_func: Callable,initial_state: dict):
    print(name)
    graph = StateGraph(state_schema)
    graph.add_node("node",node_func)
    graph.add_edge(START,"node")
    graph.add_edge("node",END)
    agent=graph.compile()
    final_state=agent.invoke(initial_state)
    print(final_state)

initial_state={
    "count":1
}

run_example("Example 1",CounterState,increase_count,initial_state)