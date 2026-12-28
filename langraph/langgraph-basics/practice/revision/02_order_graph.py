from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class OrderState(TypedDict):
    product:str
    price:float
    quantity:int
    total:float

def calculate_total(state:OrderState):
    total=state["price"]*state["quantity"]
    return {
        "total":total
    }

def apply_discount(state:OrderState):
    return {
        "total":state["total"]*0.9
    }

graph=StateGraph(OrderState)
graph.add_node("calculate_total",calculate_total)
graph.add_node("apply_discount",apply_discount)
graph.add_edge(START,"calculate_total")
graph.add_edge("calculate_total","apply_discount")
graph.add_edge("apply_discount",END)

agent=graph.compile()
initial_state={
    "product":"apple",
    "price":1.23,
    "quantity":2
}
final_state=agent.invoke(initial_state)
print(final_state)
