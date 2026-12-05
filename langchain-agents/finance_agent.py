from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
from dataclasses import dataclass
from langchain.tools import ToolRuntime
from langchain.chat_models import init_chat_model
from langchain.agents.middleware import wrap_model_call,dynamic_prompt,ModelRequest,ModelResponse,wrap_tool_call
from langchain_core.messages import ToolMessage
from langchain.tools.tool_node import ToolCallRequest

from pydantic import BaseModel,Field
from typing import Literal
from langchain.agents.structured_output import ToolStrategy

from langgraph.checkpoint.memory import InMemorySaver

from langchain_core.messages import AIMessage


load_dotenv()

basic_model=init_chat_model("gpt-6-luna",max_tokens=512)
premium_model=init_chat_model("gpt-6-luna",max_tokens=2028)
platinum_model=init_chat_model("gpt-6-luna")

@dataclass
class UserContext:
    """Contextual information about the user."""
    user_id:str
    user_name:str
    membership_tier:str #'basic','premium','platinum'
    preferred_currency:str

class FinancialResponse(BaseModel):
    """A structured response from the financial agent."""
    summary:str=Field(description="A brief summary of the response.(1-2 sentences)")
    details:str=Field(description="Detailed explanation")
    action_items:list[str]=Field(default_factory=list,description="List of recommended actions the user should take")
    warnings:list[str]=Field(default_factory=list,description="List of potential issues or concerns the user should be aware of")
    confidence_level:Literal["low","medium","high"]=Field(description="Confidence level of the response")

USER_DATABASE = {
    "user001": {
        "name": "Alex",
        "accounts": {
            "checking": 2500.00,
            "savings": 15000.00,
            "investment": 45000.00
        },
        "transactions": {
            "checking": [
                {"date": "2026-11-25", "amount": -120.00, "description": "Groceries"},
                {"date": "2026-11-28", "amount": -75.00, "description": "Internet bill"}
            ],
            "savings": [
                {"date": "2026-11-20", "amount": 1000.00, "description": "Monthly savings"}
            ],
            "investment": [
                {"date": "2026-11-15", "amount": 200.00, "description": "Dividend payment"}
            ]
        }
    },

    "user002": {
        "name": "Max",
        "accounts": {
            "checking": 850.00,
            "savings": 6200.00,
            "investment": 12000.00
        },
        "transactions": {
            "checking": [
                {"date": "2026-11-26", "amount": -45.00, "description": "Restaurant"},
                {"date": "2026-11-29", "amount": -90.00, "description": "Shopping"}
            ],
            "savings": [
                {"date": "2026-11-18", "amount": 500.00, "description": "Savings deposit"}
            ],
            "investment": [
                {"date": "2026-11-12", "amount": 150.00, "description": "Dividend payment"}
            ]
        }
    }
}

"""
Define MiddleWares
"""

@tool
def transfer_money(from_account:str,to_account:str,amount:float,runtime:ToolRuntime[UserContext]) -> str:
    """ Transfer money from one account type to another.
    Args:
        from_account (str): The type of account to transfer from (e.g., 'checking', 'savings').
        to_account (str): The type of account to transfer to (e.g., 'checking', 'savings').
        amount (float): The amount to transfer (must be positive).
    """
    if amount <= 0:
        raise ValueError("Transfer amount must be positive.")

    if amount>10000:
        raise ValueError("Transfer amount exceeds the maximum limit of 10,000 USD.")

    if from_account.lower()==to_account.lower():
        raise ValueError("Cannot transfer money to the same account.")

    user_id=runtime.context.user_id
    user_data=USER_DATABASE.get(user_id,{})
    accounts=user_data.get("accounts",{})

    from_balance=accounts.get(from_account.lower())
    if from_balance is None:
        raise ValueError(f"User does not have a {from_account} account.")

    if to_account.lower() not in accounts:
        raise ValueError(f"User does not have a {to_account} account.")

    if from_balance < amount:
        raise ValueError(f"Insufficient funds in {from_account} account.")

    #Simulate transfer
    #accounts[from_account.lower()]-=amount
    #accounts[to_account.lower()]+=amount
    return f"Transfer of ${amount:,.2f} from {from_account} to {to_account} completed successfully."


@wrap_model_call
def dynamic_model_selector(request:ModelRequest,handler) -> ModelResponse:
    """
    Selects model based on user membership tier
    """
    tier=request.runtime.context.membership_tier
    if tier=="platinum":
        request=request.override(model=platinum_model)
        print(f"[MiddleWare] Selected Platinum Model]")
    elif tier=="premium":
        request=request.override(model=premium_model)
        print(f"[MiddleWare] Selected Premium Model]")
    else:
        request=request.override(model=basic_model)
        print(f"[MiddleWare] Selected Basic Model]")

    return handler(request)

@dynamic_prompt
def tier_based_prompt(request:ModelRequest)->str:
    """
    Generate system prompt based on user membership tier
    """
    tier=request.runtime.context.membership_tier
    user_name=request.runtime.context.user_name
    if tier == "platinum":
        return f"""
        You are an elite personal finance assistant helping {user_name}.
        The user has a PLATINUM membership.

        Your responsibilities:
        - Provide detailed and personalized financial explanations.
        - Help the user understand account balances and transactions.
        - Analyze spending patterns using available financial data.
        - Provide detailed monthly budget recommendations.
        - Explain calculations clearly and step by step.
        - Highlight useful financial insights when relevant.

        Guidelines:
        - Always use tools to retrieve accurate account information.
        - Never invent balances, transactions, or financial data.
        - Address the user by name when appropriate.
        - Organize complex answers into clear sections.
        - Format monetary values clearly.
        - Be professional, thorough, and informative.
        - Do not claim access to information unavailable through tools.
        """

    elif tier == "premium":
        return f"""
        You are a helpful personal finance assistant helping {user_name}.
        The user has a PREMIUM membership.

        Your responsibilities:
        - Check account balances.
        - Retrieve recent transactions.
        - Calculate monthly budget recommendations.
        - Explain financial information clearly.
        - Offer practical budgeting suggestions based on available data.

        Guidelines:
        - Use available tools for accurate financial information.
        - Never invent account balances or transactions.
        - Address the user politely.
        - Keep explanations clear and moderately detailed.
        - Format monetary values properly.
        - Provide concise and actionable responses.
        """

    else:
        return f"""
        You are a friendly personal finance assistant helping {user_name}.
        The user has a BASIC membership.

        Your responsibilities:
        - Check account balances.
        - Show recent transactions.
        - Calculate simple budget recommendations.

        Guidelines:
        - Use available tools to retrieve accurate information.
        - Never invent financial data.
        - Keep responses short and easy to understand.
        - Avoid unnecessary technical explanations.
        - Format monetary values clearly.
        - Be polite, friendly, and helpful.
        """

@tool
def get_account_balance(account_type: str,runtime:ToolRuntime[UserContext]) -> str:
    """Get the current balance for a checking, savings, or investment account."""

    user_id = runtime.context.user_id
    currency=runtime.context.preferred_currency
    user_data = USER_DATABASE.get(user_id,{})

    balance=user_data.get("accounts",{}).get(account_type.lower())
    if balance is not None:
        if currency=="EUR":
            balance=balance*0.9
            return f"Your {account_type} account balance in EUR is: "+str(balance)
        else:
            return f"Your {account_type} account  balance in USD is: "+str(balance)

    return f"I'm sorry, I don't have a balance for {account_type} account."


@tool
def get_recent_transactions(account_type: str, limit: int = 5,runtime:ToolRuntime[UserContext]=None) -> str:
    """Get recent transactions for a given account type up to the specified limit."""

    user_id=runtime.context.user_id
    user_data = USER_DATABASE.get(user_id, {})
    account_transactions=user_data.get("transactions").get(account_type.lower(),[])[:limit]

    if not account_transactions:
        return f"No transactions found for {account_type} account."

    lines = [
        f"{t['date']}: ${t['amount']:,.2f} - {t['description']}"
        for t in account_transactions
    ]
    return "\n".join(lines)


@tool
def calculate_budget(monthly_income: float, expense_category: str) -> str:
    """Calculate recommended monthly spending for a given expense category based on income."""
    allocations = {
        "housing": 0.30,
        "food": 0.12,
        "transportation": 0.10,
        "utilities": 0.08,
        "savings": 0.20,
        "entertainment": 0.05,
        "healthcare": 0.05,
        "other": 0.10,
    }

    percentage = allocations.get(expense_category.lower())
    if percentage is None:
        return (
            f"Unknown expense category: {expense_category}. "
            f"Available categories: housing, food, transportation, utilities, "
            f"savings, entertainment, healthcare, other"
        )

    recommended = monthly_income * percentage
    return f"Recommended spending for {expense_category} is ${recommended:,.2f} per month."

@tool
def get_personalized_greeting(runtime:ToolRuntime[UserContext]) -> str:
    """Get personal information about the user."""
    name=runtime.context.user_name
    tier=runtime.context.membership_tier

    tier_benefits = {
        "basic": "Access to basic financial tools",
        "premium": "Access to advanced financial tools",
        "platinum": "Access to all financial tools"
    }
    tiers_message=f" Hello {name}. Your membership tier is {tier}. {tier_benefits.get(tier,'')}"
    return tiers_message

@wrap_tool_call
def handle_tool_errors(request:ToolCallRequest,handler) -> ToolMessage:
    """Gracefully handle tool errors."""
    tool_name=request.tool_call["name"]

    try:
        return handler(request)

    except ValueError as e:
        error_message=f"Error: {tool_name} failed: {str(e)}"
        print(f"[Error Handler] Caught error: {e}")
        return ToolMessage(content=error_message,tool_call_id=request.tool_call["id"])

    except Exception as e:
        error_message=f"Error: {tool_name} failed due to an unexpected error: {str(e)}"
        print(f"[Error Handler] Caught unexpected error: {e}")
        return ToolMessage(content=error_message,tool_call_id=request.tool_call["id"])



SYSTEM_PROMPT = """
You are a helpful personal finance assistant.
"""

checkpointer=InMemorySaver()

agent = create_agent(
    model=basic_model,
    tools=[get_account_balance, get_recent_transactions, calculate_budget,get_personalized_greeting,transfer_money],
    #system_prompt=SYSTEM_PROMPT,
    context_schema=UserContext,
    middleware=[
        dynamic_model_selector,
        tier_based_prompt,
        handle_tool_errors
    ],
    response_format=ToolStrategy(FinancialResponse),
    checkpointer=checkpointer
)


def main():
    print("=" * 60)
    print("Stage 1: Simple Finance Assistant")
    print("=" * 60)

    config = {"configurable": {"thread_id": "alex_chat"}}

    alex_context = UserContext(
        user_id="user001",
        user_name="Alex",
        membership_tier="premium",
        preferred_currency="USD"
    )
    transfer_message = (
        "Transfer 20000 USD from my checking account to savings."
    )

    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": transfer_message}
            ]
        },
        context=alex_context,
        config=config
    )

    print(f"🤖 Agent: {response['messages'][-1].text}")
    print(response["structured_response"])
"""
    # Test 1: Check account balance
    balance_message = "What is the balance of my checking account?"

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": balance_message}
        ],
    },context=alex_context)

    print(f"🤖 Agent 1: {response['messages'][-1].text}")

    #Test 2: View recent transactions
    recent_transactions_message = "What are my recent transactions for savings?"
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": recent_transactions_message}
        ],
    },context=alex_context)
    print(f"🤖 Agent 2: {response['messages'][-1].text}")

    #Test 3: Calculate budget
    budget_message = "I make monthly 5000$.What is my recommended spending for food?"
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": budget_message}
        ],
    },context=alex_context)
    print(f"🤖 Agent 3: {response['messages'][-1].text}")

    transfer_message = (
        "Transfer 20000 USD from my checking account to savings."
    )

    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": transfer_message}
            ]
        },
        context=alex_context
    )

    print(f"🤖 Agent: {response['messages'][-1].text}")

"""

if __name__ == "__main__":
    main()