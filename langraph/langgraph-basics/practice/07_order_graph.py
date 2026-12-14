from langgraph.graph import StateGraph,START,END
from typing import Annotated,List,TypedDict
from langgraph.graph.message import add_messages

class OrderState(TypedDict):
    product:str
    price:float
    quantity:int
    total:float
    messages:Annotated[list,add_messages]

graph=StateGraph(OrderState)

def calculate_total(state:OrderState):
    message=f"The total is {state['price']*state['quantity']}"
    return {
        "total":state["price"]*state["quantity"],
        "messages":[message]
    }

def apply_discount(state:OrderState):
    message=f"The discount is 10%"
    return {
        "total":state["total"]*0.9,
        "messages":[message]
    }

graph.add_node("calculate_total",calculate_total)
graph.add_node("apply_discount",apply_discount)

graph.add_edge(START,"calculate_total")
graph.add_edge("calculate_total","apply_discount")
graph.add_edge("apply_discount",END)

agent=graph.compile()

initial_state={
    "product":"apple",
    "price":1.23,
    "quantity":2,
    "messages":[]
}
final_state=agent.invoke(initial_state)
print(final_state)