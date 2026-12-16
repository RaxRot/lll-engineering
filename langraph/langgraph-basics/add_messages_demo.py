from typing import Annotated,TypedDict,List
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage,HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm=ChatOpenAI(model="gpt-6-luna")

class AgentState(TypedDict):
    messages:Annotated[List[BaseMessage],add_messages]

def chat_node(state:AgentState)->dict:
    conversation_history=state["messages"]

    response=llm.invoke(conversation_history)
    return {
        "messages":response
    }

graph=StateGraph(AgentState)
graph.add_node("chat_node",chat_node)
graph.add_edge(START,"chat_node")
graph.add_edge("chat_node",END)

agent=graph.compile()

messages_1=[HumanMessage(content="Hello,My name is Vlad")]
turn1_state=agent.invoke({"messages":messages_1})
print(turn1_state)

messages_2=[HumanMessage(content="How are you?")]
turn2_state=agent.invoke({
    "messages":turn1_state["messages"]+messages_2
})
print(turn2_state)