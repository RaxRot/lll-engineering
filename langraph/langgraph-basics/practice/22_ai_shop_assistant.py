from typing import Annotated, Callable
from operator import add
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class ShopState(MessagesState):
    customer:str
    product:str
    price:float
    quantity:int
    total:float
    discount:float
    turn_count:Annotated[int,add]
    logs:Annotated[list[str],add]

def calculate_total(state:ShopState):
    total=state["price"]*state["quantity"]
    logs=["Order is calculated"]
    return {
        "total":total,
        "logs":logs
    }

def apply_discount(state: ShopState):
    discount = state["total"] * (state["discount"] / 100)
    logs = ["Discount is applied"]
    return {
        "total": state["total"] - discount,
        "logs": logs
    }

def shop_assistant(state:ShopState):
    system_message = SystemMessage(
        content=f"You are a shop assistant. "
                f"Customer: {state['customer']}. "
                f"Product: {state['product']}. "
                f"Price: {state['price']}. "
                f"Quantity: {state['quantity']}. "
                f"Total after discount: {state['total']}."
    )
    history_message=state["messages"]
    all_messages = [system_message] + history_message
    response=llm.invoke(all_messages)
    return {
        "messages": response,
        "logs": ["AI responded"]
    }

def update_statistics(state: ShopState):
    return {
        "turn_count": 1,
        "logs": ["Statistics updated"]
    }

graph=StateGraph(ShopState)
graph.add_node("calculate_total",calculate_total)
graph.add_node("apply_discount",apply_discount)
graph.add_node("shop_assistant",shop_assistant)
graph.add_node("update_statistics",update_statistics)
graph.add_edge(START,"calculate_total")
graph.add_edge("calculate_total","apply_discount")
graph.add_edge("apply_discount","shop_assistant")
graph.add_edge("shop_assistant","update_statistics")
graph.add_edge("update_statistics",END)

agent=graph.compile()

initial_state={
    "customer":"John",
    "product":"Laptop",
    "price":1000.0,
    "quantity":2,
    "discount":10,
    "total":0,
    "turn_count":0,
    "logs":[],
    "messages":[HumanMessage(content="How much is my order?")]
}

result=agent.invoke(initial_state)
print("Total:", result["total"])
print("Turn count:", result["turn_count"])
print("Logs:", result["logs"])
for message in result["messages"]:
    print(message.content)

new_message=HumanMessage(content="What is my name?")
all_messages=result["messages"]+[new_message]
result = agent.invoke({
    **result,
    "messages": all_messages
})
print(result["messages"][-1].content)