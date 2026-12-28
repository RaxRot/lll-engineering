from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import RetryPolicy
import random

class WeatherState(TypedDict):
    city:str
    temperature:float
    conditions:str

class ApiError(Exception):
    """Simulated Error"""
    pass

def fetch_weather(state:WeatherState):
    city=state["city"]
    """Simulate API call"""
    if random.random()<0.5:
        print(f"API call failed for {city}")
        raise ApiError("Weather API is down")

    print(f"API call successful for {city}")
    temperature=random.uniform(10,30)
    conditions=random.choice(["sunny","cloudy","rainy"])
    return {"temperature":temperature,"conditions":conditions}

def format_result(state:WeatherState):
    print(f"The temperature in {state['city']} is {state['temperature']} and the conditions are {state['conditions']}.")
    return state

builder=StateGraph(WeatherState)
builder.add_node("fetch_weather",fetch_weather,retry_policy=RetryPolicy(
    max_attempts=5,
    initial_interval=1,
    backoff_factor=2.0,
    max_interval=10.0,
    jitter=True,
    retry_on=[ApiError]
))
builder.add_node("format_result",format_result)

builder.add_edge(START,"fetch_weather")
builder.add_edge("fetch_weather","format_result")
builder.add_edge("format_result",END)

graph=builder.compile()
final_state=graph.invoke({"city":"New York"})
print(final_state)