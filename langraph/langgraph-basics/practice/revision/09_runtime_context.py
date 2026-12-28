from typing import TypedDict
from dataclasses import dataclass
from langgraph.graph import StateGraph, START, END
from langgraph.runtime import Runtime

class ShopState(TypedDict):
    product:str
    result:str

@dataclass
class ShopContext:
    shop_name:str

def shop_node(state: ShopState, runtime: Runtime[ShopContext]):
    shop_name=runtime.context.shop_name
    return {"result":f"Shopping at {shop_name}"}

graph=StateGraph(ShopState,context_schema=ShopContext)
graph.add_node("shop_node",shop_node)
graph.add_edge(START,"shop_node")
graph.add_edge("shop_node",END)
agent=graph.compile()

graph_context = ShopContext(shop_name="My Shop")
initial_state={
    "product":"apple"
}
final_state=agent.invoke(initial_state,context=graph_context)
print(final_state)