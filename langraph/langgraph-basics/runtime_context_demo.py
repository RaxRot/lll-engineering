from dataclasses import dataclass
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.runtime import Runtime

class GraphState(TypedDict):
    input:str
    result:str

@dataclass
class MyGraphContext:
    user_agent:str
    docs_url:str="https://docs.langchain.com/"
    db_connection_string:str="mysql://root:password@localhost:3306/mydatabase"

def context_access_node(state:GraphState,runtime:Runtime[MyGraphContext]):
    print("Executing 'context_access_node'")
    user_agent=runtime.context.user_agent
    docs_url=runtime.context.docs_url
    db_connection_string=runtime.context.db_connection_string

    print(f"--- Accessed User Agent: {user_agent} ---")
    print(f"--- Accessed Docs URL: {docs_url} ---")
    print(f"--- Accessed DB Connection String: {db_connection_string} ---")

    return {
        "result":f"Connection done!\n User Agent: {user_agent}\nDocs URL: {docs_url}\nDB Connection String: {db_connection_string}"
    }

builder=StateGraph(GraphState,context_schema=MyGraphContext)
builder.add_node("context_access_node",context_access_node)
builder.add_edge(START,"context_access_node")
builder.add_edge("context_access_node",END)
agent=builder.compile()

initial_state={
    "input":"My name is Vlad"
}

context={
    "user_agent":"Mozilla/5.0"
}

response=agent.invoke(initial_state,context=context)
print(response)
