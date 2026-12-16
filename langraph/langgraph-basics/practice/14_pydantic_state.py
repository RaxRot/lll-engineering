from pydantic import BaseModel
from langgraph.graph import StateGraph, START, END

class ProductState(BaseModel):
    product:str="Laptop"
    price:float=1000.0

def apply_discount(state:ProductState):
    return {
        "price":state.price*0.9
    }

graph=StateGraph(ProductState)
graph.add_node("apply_discount",apply_discount)
graph.add_edge(START,"apply_discount")
graph.add_edge("apply_discount",END)

agent=graph.compile()
final_state=agent.invoke(ProductState())
print(final_state)