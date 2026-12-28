from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.runtime import Runtime

class GraphState(TypedDict):
    product:str
    result:str

class ContextSchema(TypedDict):
    shop_name:str

def shop_node(state: GraphState, runtime: Runtime[ContextSchema]):
    shop_name = runtime.context["shop_name"]
    print(f"Shopping at {shop_name}")
    return {"result": f"Shopping at {shop_name}"}

graph=StateGraph(GraphState,context_schema=ContextSchema)
graph.add_node("shop_node",shop_node)
graph.add_edge(START,"shop_node")
graph.add_edge("shop_node",END)
agent=graph.compile()

graph_context={
    "shop_name":"My Shop"
}
initial_state={
    "product":"apple"
}
final_state=agent.invoke(initial_state,context=graph_context)
print(final_state)