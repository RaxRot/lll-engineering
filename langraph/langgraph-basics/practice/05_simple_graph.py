from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

class ShopState(TypedDict):
    product:str
    price:float
    messages:Annotated[list,add_messages]

graph=StateGraph(ShopState)



def describe_product(state:ShopState):
    message=f"The price of {state['product']} is {state['price']}"
    return {"messages":[message]}

graph.add_node("my_node",describe_product)

graph.add_edge(START,"my_node")
graph.add_edge("my_node",END)

agent=graph.compile()

initial_state={
    "product":"apple",
    "price":1.23,
    "messages":[]
}

final_state=agent.invoke(initial_state)
print(final_state)

