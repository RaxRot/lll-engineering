from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class GreetingState(TypedDict):
    name:str
    result:str

def greet_node(state:GreetingState):
    return {"result":f"Hello {state['name']}"}


graph=StateGraph(GreetingState)
graph.add_node("greet_node",greet_node)
graph.add_edge(START,"greet_node")
graph.add_edge("greet_node",END)
agent=graph.compile()

initial_state={"name":"John"}
final_state=agent.invoke(initial_state)
print(final_state)