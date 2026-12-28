from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm=ChatOpenAI(model="gpt-6-luna")

class ChatState(MessagesState):
    turn_count:int

def first_node(state:ChatState):
    history_messages = state["messages"]
    response = llm.invoke(history_messages)
    return {
        "messages": response
    }

def second_node(state:ChatState):
    return {
        "turn_count":state["turn_count"]+1
    }

graph=StateGraph(ChatState)
graph.add_node("first_node",first_node)
graph.add_node("second_node",second_node)
graph.add_edge(START,"first_node")
graph.add_edge("first_node","second_node")
graph.add_edge("second_node",END)

agent=graph.compile()

initial_state={
    "messages":[HumanMessage(content="My name is Vlad")],
    "turn_count":0
}
final_state=agent.invoke(initial_state)

new_message = HumanMessage(content="What is my name?")
conversation = final_state["messages"] + [new_message]
initial_state=ChatState(messages=conversation,turn_count=final_state["turn_count"])
final_state=agent.invoke(initial_state)
for message in final_state["messages"]:
    print(message.content)