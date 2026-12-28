from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class ChatState(MessagesState):
    pass

def chat_node(state:ChatState):
    conversation_history = state["messages"]
    response=llm.invoke(conversation_history)
    return {
        "messages":response
    }

graph=StateGraph(ChatState)
graph.add_node("chat_node",chat_node)
graph.add_edge(START,"chat_node")
graph.add_edge("chat_node",END)

agent=graph.compile()
initial_state=ChatState(messages=[HumanMessage(content="My name is Vlad")])
final_state=agent.invoke(initial_state)


new_message = HumanMessage(content="What is my name?")
conversation = final_state["messages"] + [new_message]
initial_state=ChatState(messages=conversation)
final_state=agent.invoke(initial_state)
for message in final_state["messages"]:
    print(f"{message.type}: {message.content}")
