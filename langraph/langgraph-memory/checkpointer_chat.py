from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END,MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
load_dotenv()

llm=ChatOpenAI(model="gpt-6-luna")

def chat_bot(state:MessagesState):
    messages=state["messages"]
    response=llm.invoke(messages)
    return{
        "messages":response
    }

builder=StateGraph(MessagesState)
builder.add_node(chat_bot)
builder.add_edge(START,"chat_bot")
builder.add_edge("chat_bot",END)

checkpointer=InMemorySaver()
graph=builder.compile(checkpointer=checkpointer)
config={
    "configurable":{
        "thread_id":"12345"
    }
}

message1="Hi i am vlad i am AI Engineer"

input1={
    "messages":[HumanMessage(content=message1)]
}

result=graph.invoke(input1,config=config)
print(result["messages"][-1])

message2="What is my name?"
input2={
    "messages":[HumanMessage(content=message2)]
}
result=graph.invoke(input2,config=config)
print(result["messages"][-1])