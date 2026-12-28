from pydantic import BaseModel
from langgraph.graph import StateGraph, START, END

class OrderState(BaseModel):
    customer:str="John"
    product:str="Laptop"
    price:float=1000.0
    quantity:int=2
    discount:float=10
    total:float=0
    tax:float=0
    result:str=""

def calculate_total(state:OrderState):
    total=state.price*state.quantity
    return {
        "total":total
    }

def apply_discount(state: OrderState):
    discount = state.total * (state.discount / 100)
    total = state.total - discount

    return {"total": total}

def apply_tax(state:OrderState):
    tax=state.total*0.2
    total=state.total+tax
    return {
        "total":total,
        "tax":tax
    }

def generate_receipt(state:OrderState):
    result=f"Thank you for your order! Total: {state.total}."
    return {
        "result":result
    }

graph=StateGraph(OrderState)
graph.add_node("calculate_total",calculate_total)
graph.add_node("apply_discount",apply_discount)
graph.add_node("apply_tax",apply_tax)
graph.add_node("generate_receipt",generate_receipt)
graph.add_edge(START,"calculate_total")
graph.add_edge("calculate_total","apply_discount")
graph.add_edge("apply_discount","apply_tax")
graph.add_edge("apply_tax","generate_receipt")
graph.add_edge("generate_receipt",END)

agent=graph.compile()
final_state=agent.invoke(OrderState())
print(final_state)