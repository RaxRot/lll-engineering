from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

class PersonState(TypedDict):
    name:str
    age:int
    messages:Annotated[list,add_messages]

graph=StateGraph(PersonState)

def increase_age(state:PersonState):
    message=f"{state['name']} is {state['age']+1} years old"
    return {"age":state["age"]+1,"messages":[message]}

graph.add_node("increase_age",increase_age)
graph.add_edge(START,"increase_age")
graph.add_edge("increase_age",END)

agent=graph.compile()
initial_state={
    "name":"John",
    "age":25,
    "messages":[]
}
final_state=agent.invoke(initial_state)
print(final_state)