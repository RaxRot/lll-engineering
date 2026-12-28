from typing import TypedDict, Annotated
from dataclasses import dataclass
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.runtime import Runtime

class BankState(TypedDict):
    customer:str
    balance:float
    amount:float
    status:str
    logs:Annotated[list[str],add]

@dataclass
class BankContext:
    bank_name:str
    is_open:bool

def check_bank(state:BankState, runtime:Runtime[BankContext]):
    bank_name=runtime.context.bank_name
    message=f"Welcome to {bank_name}"
    return {"logs":[message]}

def route_bank(state:BankState,runtime:Runtime[BankContext]):
    if not runtime.context.is_open:
        return "bank_closed"
    return "check_balance"

def bank_closed(state:BankState,runtime:Runtime[BankContext]):
    bank_name=runtime.context.bank_name
    message=f"Bank {bank_name} is closed"
    return {"logs":[message],"status":"closed"}

def check_balance(state:BankState):
    return {
        "logs":["Checking balance"]
    }

def route_balance(state:BankState):
    if state["balance"]>=state["amount"]:
        return "withdraw_money"
    else:
        return "reject_withdraw"

def reject_withdraw(state:BankState):
    return {
        "logs":["Insufficient balance"],
        "status":"rejected"
    }
def withdraw_money(state:BankState):
    balance=state["balance"]-state["amount"]
    return {
        "balance":balance,
        "logs":["Money withdrawn successfully"],
        "status":"success"
    }

graph = StateGraph(BankState, context_schema=BankContext)
graph.add_node("check_bank",check_bank)
graph.add_node("bank_closed",bank_closed)
graph.add_node("check_balance",check_balance)
graph.add_node("reject_withdraw",reject_withdraw)
graph.add_node("withdraw_money",withdraw_money)

graph.add_edge(START,"check_bank")
graph.add_conditional_edges("check_bank",route_bank)
graph.add_edge("bank_closed",END)
graph.add_conditional_edges("check_balance",route_balance)
graph.add_edge("reject_withdraw",END)
graph.add_edge("withdraw_money",END)

agent=graph.compile()

initial_state={
    "customer":"John",
    "balance":100,
    "amount":50,
}
bank_context=BankContext(bank_name="Bank of ABC",is_open=True)
final_state=agent.invoke(initial_state,context=bank_context)
print(final_state)
