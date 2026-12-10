from dotenv import load_dotenv
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime

load_dotenv()

from langchain.agents.middleware import dynamic_prompt, ModelRequest
from langchain.agents.middleware import wrap_tool_call
from langchain.tools.tool_node import ToolCallRequest
from langchain.messages import ToolMessage

from langgraph.checkpoint.memory import InMemorySaver

from pydantic import BaseModel, Field
from langchain.agents.structured_output import ToolStrategy

memory = InMemorySaver()

products = {
    "laptop": {"price": 1200, "stock": 5},
    "keyboard": {"price": 80, "stock": 10},
    "mouse": {"price": 30, "stock": 15},
    "monitor": {"price": 300, "stock": 3},
}

class ShopResult(BaseModel):
    product_name:str=Field(description="The name of the product.")
    regular_price:float=Field(description="The regular price of the product.")
    final_price:float=Field(description="The final price of the product.")
    discount_percent:float=Field(description="The discount percentage.")
    available:bool=Field(description="Whether the product is available.")

@dataclass
class ShopContext:
    customer_name:str
    membership:str
    discount_percent:int

customer=ShopContext(customer_name="Max",membership="premium",discount_percent=10)

@tool
def check_stock(product_name: str) -> str:
    """Check product stock availability."""
    if product_name.lower() not in products:
        raise ValueError("Unknown product.")
    return f"We have {products[product_name.lower()]['stock']} {product_name}s in stock."

@tool
def get_price(product_name: str) -> str:
    """Get the price of a product."""
    if product_name.lower() not in products:
        raise ValueError("Unknown product.")
    return f"The price of {product_name} is ${products[product_name.lower()]['price']}"

@tool
def calculate_discounted_price(product_name: str,runtime: ToolRuntime[ShopContext])->str:
    """Calculate the discounted price of a product.
    Always give full price, and discount in the output."""
    discount=runtime.context.discount_percent
    membership=runtime.context.membership

    if product_name.lower() not in products:
        raise ValueError("Unknown product.")
    return (f"The discounted price of {product_name} is ${products[product_name.lower()]['price']*(1-discount/100)}."
            f" The original price was ${products[product_name.lower()]['price']}. Your membership is {membership}.")

@dynamic_prompt
def shop_dynamic_prompt(request: ModelRequest)->str:
    customer_name=request.runtime.context.customer_name
    membership=request.runtime.context.membership
    if membership == "premium":
        return (
            f"You are a helpful shop assistant. "
            f"The customer's name is {customer_name}. "
            f"Address the customer by their name, but never introduce yourself as them. "
            f"The customer has a premium membership. "
            f"Always use the available tools to check product prices, stock, and discounts. "
            f"Use the conversation history to understand which product the customer means. "
            f"The store catalog has one laptop product named 'laptop'. "
            f"Do not ask for a specific laptop model when the customer asks about this catalog item. "
            f"Be friendly and use occasional emojis."
            f"After using the shop tools, return your final answer "
            f"using the ShopResult structured output tool. "
            f"Fill every required field with accurate data. "
            f"Do not finish with a plain-text answer."
        )
    else:
        return f"You are a regular assistant.Be short"

@wrap_tool_call
def handle_shop_errors(request:ToolCallRequest,handler) -> ToolMessage:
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
    tools=[check_stock,get_price,calculate_discounted_price],
    context_schema=ShopContext,
    middleware=[shop_dynamic_prompt,handle_shop_errors],
    checkpointer=memory,
    response_format=ToolStrategy(ShopResult)
)

config = {"configurable": {"thread_id": "shop_structured_test"}}

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Check whether a laptop is in stock and calculate its price with my premium discount."}
    ]
},context=customer,config=config)
print(response["messages"][-1].text)

shop_result = response.get("structured_response")

if shop_result is not None:
    print("STRUCTURED OUTPUT SUCCESS!")
    print(shop_result)
    print(shop_result.product_name)
    print(shop_result.final_price)
else:
    print("STRUCTURED OUTPUT FAILED!")

config = {"configurable": {"thread_id": "shop_streaming_test"}}
for chunk in agent.stream(
    {
        "messages": [
            {"role": "user","content": "Check the stock and discounted price of a monitor."}
        ]
    },
    stream_mode="updates",
    context=customer,
    config=config,
):
    print(chunk)