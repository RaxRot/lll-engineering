from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from dataclasses import dataclass
from langgraph.runtime import Runtime

@dataclass
class ShopContext:
    shop_name:str
    is_open:bool

class ShopState(TypedDict):
    product:str
    stock:int
    quantity:int
    result:str

def check_stock(state: ShopState):
    print("Checking stock...")
    return {}

def approve_order(state: ShopState):
    print("Approving order...")
    return {
        "result":"Order approved"
    }

def reject_order(state: ShopState):
    print("Rejecting order...")
    return {
        "result":"Order rejected"
    }

def route_order(state: ShopState,runtime:Runtime[ShopContext]):
    if not runtime.context.is_open:
        return "shop_closed"

    if state["stock"]>=state["quantity"]:
        return "approve_order"
    else:
        return "reject_order"

def shop_closed(state: ShopState, runtime: Runtime[ShopContext]):
    shop_name=runtime.context.shop_name
    return {"result":""f"Shop {shop_name} is closed."}

graph=StateGraph(ShopState,context_schema=ShopContext)
graph.add_node("check_stock",check_stock)
graph.add_node("approve_order",approve_order)
graph.add_node("reject_order",reject_order)
graph.add_node("shop_closed",shop_closed)

graph.add_edge(START,"check_stock")
graph.add_conditional_edges("check_stock",route_order)
graph.add_edge("approve_order",END)
graph.add_edge("reject_order",END)
graph.add_edge("shop_closed",END)

agent=graph.compile()

shop_context = ShopContext(
    shop_name="Smart Shop",
    is_open=True
)

initial_state={
    "product":"Laptop",
    "stock":10,
    "quantity":5
}
final_state=agent.invoke(initial_state,context=shop_context)
print(final_state)