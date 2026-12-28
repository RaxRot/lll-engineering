from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

class BankState(TypedDict):
    balance:int
    amount:int
    status:str

def check_balance(state: BankState):
    balance = state["balance"]
    amount = state["amount"]

    if balance>=amount:
        return Command(
            update={"status": "Balance is sufficient"},
            goto="transfer_money"
        )
    else:
        return Command(
            update={"status": "Insufficient balance"},
            goto="reject_transfer"
        )

def transfer_money(state: BankState):
    balance = state["balance"]
    amount = state["amount"]
    new_balance = balance - amount
    return {
        "balance": new_balance,
        "status": "Money transferred successfully"
    }
def reject_transfer(state: BankState):
    return {
        "status": "Transfer rejected"
    }

builder = StateGraph(BankState)

builder.add_node("check_balance", check_balance)
builder.add_node("transfer_money", transfer_money)
builder.add_node("reject_transfer", reject_transfer)

builder.add_edge(START, "check_balance")
builder.add_edge("transfer_money", END)
builder.add_edge("reject_transfer", END)

agent=builder.compile()

initial_state={
    "balance":100,
    "amount":50
}
final_state=agent.invoke(initial_state)
print(final_state)