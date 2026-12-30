from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

def customer_support(state:MessagesState):
    messages=state["messages"]
    response=llm.invoke(messages)
    return {
        "messages":response
    }

builder=StateGraph(MessagesState)
builder.add_node(customer_support)
builder.add_edge(START,"customer_support")
builder.add_edge("customer_support",END)

checker = InMemorySaver()
agent = builder.compile(checkpointer=checker)

config1 = {
    "configurable": {
        "thread_id": "12345"
    }
}

config2 = {
    "configurable": {
        "thread_id": "67890"
    }
}

# Customer 1 — John

message1 = {
    "messages": [
        HumanMessage(content="Hi, my name is John. My order number is 1001. My laptop is broken.")
    ]
}

result = agent.invoke(message1, config=config1)

message2 = {
    "messages": [
        HumanMessage(content="What is my name, my order number and problem?")
    ]
}

result = agent.invoke(message2, config=config1)
print(result["messages"][-1].content)


# Customer 2 — Alice

message1 = {
    "messages": [
        HumanMessage(content="Hi, my name is Alice. My order number is 2002. My phone has not been delivered.")
    ]
}

result = agent.invoke(message1, config=config2)

message2 = {
    "messages": [
        HumanMessage(content="What is my name, my order number and problem?")
    ]
}

result = agent.invoke(message2, config=config2)
print(result["messages"][-1].content)