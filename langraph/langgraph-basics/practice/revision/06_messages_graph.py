from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from operator import add


class ChatState(MessagesState):
    turn_count:Annotated[int,add]

def chat_node(state:ChatState):
    message=state["messages"][-1]
    new_message=AIMessage(content=f"I am a bot. {message.content}")
    return {
        "messages":[new_message]
    }

def update_turn_count(state:ChatState):
    return {
        "turn_count":+1
    }

graph=StateGraph(ChatState)
graph.add_node(chat_node)
graph.add_node(update_turn_count)
graph.add_edge(START,"chat_node")
graph.add_edge("chat_node","update_turn_count")
graph.add_edge("update_turn_count",END)
agent=graph.compile()

initial_state={
    "messages":[HumanMessage(content="Hello")]
}
final_state=agent.invoke(initial_state)
print(final_state)