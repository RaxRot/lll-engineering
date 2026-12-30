from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

def chat_bot(state:MessagesState):
    messages=state["messages"]
    response=llm.invoke(messages)
    return {
        "messages":response
    }
builder=StateGraph(MessagesState)
builder.add_node(chat_bot)
builder.add_edge(START,"chat_bot")
builder.add_edge("chat_bot",END)

checkpointer=InMemorySaver()
configuration={
    "configurable":{
        "thread_id":"12345"
    }
}

graph=builder.compile(checkpointer=checkpointer)

message1 = "Hi, my name is Vlad. I am learning AI Engineering."
initial_state={
    "messages":[HumanMessage(content=message1)]
}
result=graph.invoke(initial_state,config=configuration)
snapshot = graph.get_state(configuration)

history = list(graph.get_state_history(configuration))
selected_snapshot = history[1]

print(selected_snapshot.next)