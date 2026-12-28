from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig

class GraphState(TypedDict):
    name:str
    result:str

def greet_node(state: GraphState, config: RunnableConfig):
    thread_id = config["configurable"]["thread_id"]
    print(f"Hello {state['name']}. You are in thread {thread_id}")
    return {"result": f"Hello {state['name']}. You are in thread {thread_id}"}

graph=StateGraph(GraphState)
graph.add_node("greet_node",greet_node)
graph.add_edge(START,"greet_node")
graph.add_edge("greet_node",END)
agent=graph.compile()

config={"configurable":{"thread_id":12345}}

result = agent.invoke({"name": "John"}, config=config)
print(result)
