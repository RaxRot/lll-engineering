from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class ShopState(TypedDict):
    prices:list[float]
    results:Annotated[list[float],add]
    total:float

class WorkerState(TypedDict):
    price:float

def distribute_tasks(state:ShopState):
    prices=state["prices"]
    tasks=[]
    for price in prices:
        tasks.append(Send("apply_discount",{"price":price}))
    return tasks

def apply_discount(state:WorkerState):
    price_with_discount=state["price"]*0.9
    return {
        "results":[price_with_discount]
    }

def calculate_total(state:ShopState):
    return {
        "total":sum(state["results"])
    }

graph=StateGraph(ShopState)
graph.add_node(apply_discount)
graph.add_node(calculate_total)

graph.add_conditional_edges(START, distribute_tasks)
graph.add_edge("apply_discount","calculate_total")
graph.add_edge("calculate_total",END)

agent=graph.compile()

initial_state={
    "prices":[100,200,300]
}
final_state=agent.invoke(initial_state)
print(final_state)
