from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_tool_call
from langchain.tools.tool_node import ToolCallRequest
from langchain.messages import ToolMessage

load_dotenv()

stock = {
    "keyboard": 5,
    "mouse": 10,
    "monitor": 2
}

@tool
def reserve_stock(product_name: str, quantity: int) -> str:
    """Reserve stock for a product. Pass product_name in singular form (e.g. 'keyboard', 'mouse', 'monitor')."""
    if product_name.lower() not in stock:
        raise ValueError("Unknown product.")
    if quantity <= 0:
        raise ValueError("Quantity must be positive.")
    if stock[product_name.lower()] < quantity:
        raise ValueError("Insufficient stock.")

    return f"Stock for {quantity} {product_name}s has been reserved."

@wrap_tool_call
def handle_stock_errors(request:ToolCallRequest,handler) -> ToolMessage:
    try:
        return handler(request)
    except ValueError as e:
        print("STOCK ERROR CAUGHT!")
        return ToolMessage(
            content=str(e),
            tool_call_id=request.tool_call["id"]
        )

agent=create_agent(
    model="gpt-6-luna",
    system_prompt="You are a helpful assistant for stock reservation.",
    tools=[reserve_stock],
    middleware=[handle_stock_errors]
)

result=agent.invoke({
    "messages":[
        {"role":"user","content":"Please reserve 8 keyboards for me."}
    ]
})
print(result["messages"][-1].text)