from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

class NumberState(TypedDict):
    numbers:list[int]
    results:Annotated[list[int],add]

class WorkerState(TypedDict):
    number:int

def multiply_number(state:WorkerState):
    result=state["number"]*2
    return {
        "results":[result]
    }

def distribute_tasks(state:NumberState):
   tasks=[]
   numbers=state["numbers"]
   for number in numbers:
       tasks.append(Send("multiply_number",{"number":number}))
   return tasks

builder=StateGraph(NumberState)
builder.add_node(multiply_number)

builder.add_conditional_edges(START,distribute_tasks)
builder.add_edge("multiply_number",END)

agent=builder.compile()

initial_state={
    "numbers":[1,2,3,4,5]
}
final_state=agent.invoke(initial_state)
print(final_state)