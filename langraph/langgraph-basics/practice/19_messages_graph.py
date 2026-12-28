from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages, MessagesState
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage

class ChatState(MessagesState):
    turn_count: int

def ai_node(state: ChatState):
    last_message = state["messages"][-1].content
    ai_message = AIMessage(content=f"I recieved your message:{last_message} and I am a fake!")
    return {
        "messages": ai_message
    }

def counter_node(state: ChatState):
    return {
        "turn_count": state["turn_count"] + 1
    }

graph=StateGraph(ChatState)
graph.add_node("ai_node",ai_node)
graph.add_node("counter_node",counter_node)

graph.add_edge(START,"ai_node")
graph.add_edge("ai_node","counter_node")
graph.add_edge("counter_node",END)
agent=graph.compile()

initial_state={
    "messages":[
        HumanMessage(content="What is the capital of France?")
    ],
    "turn_count":0
}
final_state=agent.invoke(initial_state)
for message in final_state["messages"]:
    print(message.content)