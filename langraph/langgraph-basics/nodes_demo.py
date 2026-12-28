from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig
from langgraph.runtime import Runtime

class GraphState(TypedDict):
    input:str
    results:str

class ContextSchema(TypedDict):
    user_id:str

def plain_node(state:GraphState):
    print("Executing 'plain_node'")
    return {
        "results":f"Hello {state['input']}"
    }

def node_with_config(state:GraphState,config:RunnableConfig):
    print("Executing 'node_with_config'")
    configurable = config.get("configurable", {})
    thread_id = configurable.get("thread_id")
    print(f"--- Accessed Thread ID from config: {thread_id} ---")
    return {
        "results":"Config successful accessed"
    }

def node_with_runtime(state:GraphState,runtime:Runtime[ContextSchema]):
    print("Executing node_with_runtime")
    user_id=runtime.context["user_id"]
    print(f"--- Accessed User ID from runtime: {user_id} ---")

builder=StateGraph(GraphState,context_schema=ContextSchema)
builder.add_node("plain_node",plain_node)
builder.add_node("node_with_config",node_with_config)
builder.add_node("node_with_runtime",node_with_runtime)

builder.add_edge(START,"plain_node")
builder.add_edge("plain_node","node_with_config")
builder.add_edge("node_with_config","node_with_runtime")
builder.add_edge("node_with_runtime",END)

graph=builder.compile()

initial_state={
    "input":"Vlad",
}
run_config={
    "configurable": {
        "thread_id": "RUN_12345"
    }
}
graph_context={
    "user_id":"CONTEXT_12345"
}

final_state=graph.invoke(initial_state,config=run_config,context=graph_context)

print(final_state)


