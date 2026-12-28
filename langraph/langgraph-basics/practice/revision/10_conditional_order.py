from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END

class OrderState(TypedDict):
    product:str
    price:float
    quantity:int
    stock:int
    balance:float
    total:float
    status:str
    logs:Annotated[list[str],add]

def calculate_total(state:OrderState):
    total=state["price"]*state["quantity"]
    return {
        "total":total,
        "logs":["Order is calculated"]
    }

def check_stock(state:OrderState):
    return {
        "logs":["Checking stock"]
    }

def route_stock(state:OrderState):
    if state["stock"]>=state["quantity"]:
        return "check_balance"
    else:
        return "out_of_stock"

def check_balance(state:OrderState):
    return {
        "logs":["Checking balance"]
    }

def route_balance(state:OrderState):
    if state["balance"]>=state["total"]:
        return "approve_order"
    else:
        return "insufficient_funds"

def out_of_stock(state:OrderState):
    return {
        "logs":["Out of stock"],
        "status":"rejected"
    }

def insufficient_funds(state:OrderState):
    return {
        "logs":["Insufficient funds"],
        "status":"rejected"
    }

def approve_order(state: OrderState):
    balance = state["balance"] - state["total"]
    stock = state["stock"] - state["quantity"]

    return {
        "logs": ["Order approved"],
        "balance": balance,
        "stock": stock,
        "status": "approved"
    }

graph=StateGraph(OrderState)
graph.add_node("calculate_total",calculate_total)
graph.add_node("check_stock",check_stock)
graph.add_node("check_balance",check_balance)
graph.add_node("out_of_stock",out_of_stock)
graph.add_node("insufficient_funds",insufficient_funds)
graph.add_node("approve_order",approve_order)

graph.add_edge(START,"calculate_total")
graph.add_edge("calculate_total","check_stock")
graph.add_conditional_edges("check_stock",route_stock)
graph.add_edge("out_of_stock",END)
graph.add_conditional_edges("check_balance",route_balance)
graph.add_edge("insufficient_funds",END)
graph.add_edge("approve_order",END)

agent=graph.compile()

initial_state={
    "product":"Laptop",
    "price":1000,
    "quantity":2,
    "balance":500,
    "stock":10,
    "logs":[],
}
final_state=agent.invoke(initial_state)
print(final_state)

