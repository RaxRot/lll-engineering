from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import RetryPolicy
import random

class ApiError(Exception):
    pass

class ServerState(TypedDict):
    server:str
    result:str

def fetch_data(state: ServerState):
    print("Connecting to server...")

    if random.random() < 0.8:
        print("Server is unavailable")
        raise ApiError("Server is unavailable")

    return {"result": "Data received successfully"}


graph = StateGraph(ServerState)

graph.add_node(
    "fetch_data",
    fetch_data,
    retry_policy=RetryPolicy(
        max_attempts=5,
        initial_interval=1.0,
        backoff_factor=2.0,
        max_interval=10.0,
        jitter=False,
        retry_on=[ApiError]
    )
)
graph.add_edge(START, "fetch_data")
graph.add_edge("fetch_data", END)
agent = graph.compile()
final_state = agent.invoke({"server": "https://example.com"})
print(final_state)