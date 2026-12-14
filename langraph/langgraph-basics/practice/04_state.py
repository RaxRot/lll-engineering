from typing import Annotated,TypedDict
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph
from langgraph.graph import START, END

class ChatState(TypedDict):
    username:str
    messages:Annotated[list,add_messages]

graph=StateGraph(ChatState)


def greet_user(state:ChatState):
    hello_message=f"Hello {state['username']}"
    return {
        "messages":[hello_message]
    }

graph.add_node("greet_node",greet_user)

graph.add_edge(START,"greet_node")
graph.add_edge("greet_node",END)


agent = graph.compile()

initial_state = ChatState(
    username="John",
    messages=[]
)


final_state = agent.invoke(initial_state)
print(final_state)

for message in final_state["messages"]:
    print(message.content)