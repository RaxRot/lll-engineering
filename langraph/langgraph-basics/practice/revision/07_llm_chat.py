from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

def chat_node(state: MessagesState):
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages": [response]}

graph=StateGraph(MessagesState)
graph.add_node("chat_node",chat_node)
graph.add_edge(START,"chat_node")
graph.add_edge("chat_node",END)
agent=graph.compile()

initial_state={
    "messages":[HumanMessage(content="My name is Vlad")]
}
final_state=agent.invoke(initial_state)
print(final_state)
for message in final_state["messages"]:
    print(f"{message.type}: {message.content}")

messages=[HumanMessage(content="What is my name?")]
new_state=agent.invoke({"messages":final_state["messages"]+messages})
print(new_state)
