from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class SalaryState(TypedDict):
    name:str
    salary:float
    bonus:float
    total:float

graph=StateGraph(SalaryState)

def calculate_salary(state:SalaryState):
    return {
        "total":state["salary"]+state["bonus"]
    }

def deduct_tax(state:SalaryState):
    return {
        "total":state["total"]*0.8
    }

graph.add_node("calculate_salary",calculate_salary)
graph.add_node("deduct_tax",deduct_tax)
graph.add_edge(START,"calculate_salary")
graph.add_edge("calculate_salary","deduct_tax")
graph.add_edge("deduct_tax",END)

initial_state={
    "name":"John",
    "salary":10000,
    "bonus":2000,
}
agent=graph.compile()
final_state=agent.invoke(initial_state)
print(final_state)