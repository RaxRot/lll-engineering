from typing import Annotated,TypedDict
from langgraph.graph import StateGraph,START,END,MessagesState
from langchain_core.messages import HumanMessage,AIMessage

class MyGraphState(MessagesState):
    turn_count:int

def user_node(state:MyGraphState):
    print("Executing 'user_node'")

    return {
        "messages":[HumanMessage(content="What is the weather today?")]
    }

def ai_node(state:MyGraphState):
    print("Executing 'ai_node'")

    last_message=state["messages"][-1].content

    response_content=f"I recieved your message: {last_message},however, I am a fake!But code is working"
    return {
        "messages":[AIMessage(content=response_content)]
    }

def counter_node(state:MyGraphState):
    print("Executing 'counter_node'")
    return {
        "turn_count":state["turn_count"]+1
    }

graph=StateGraph(MyGraphState)
graph.add_node(user_node)
graph.add_node(ai_node)
graph.add_node(counter_node)

graph.add_edge(START,"user_node")
graph.add_edge("user_node","ai_node")
graph.add_edge("ai_node","counter_node")
graph.add_edge("counter_node",END)

agent=graph.compile()

initial_state={
    "turn_count":0
}

final_state=agent.invoke(initial_state)
print("--------------Final State-------")
print(final_state)
