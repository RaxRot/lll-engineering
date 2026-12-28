from typing import TypedDict,Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class GraphState(TypedDict):
    temperature:int
    status_message:str
    warning_sent:bool
    final_action_performed:str

def check_temperature_node(state:GraphState)->Command[Literal["warn_user","success"]]:
    temperature=state["temperature"]
    if temperature>25:
        return Command("warn_user","Temperature is too high")
    else:
        return Command("success","Temperature is ok")