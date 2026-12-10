from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool

load_dotenv()


@tool
def check_stock(product_name :str)->str:
    """Check stock availability of a product. Pass product_name in singular form (e.g. 'keyboard', 'mouse', 'headset')."""
    stock = {
        "keyboard": 7,
        "mouse": 12,
        "headset": 0,
        "monitor": 4
    }
    if product_name.lower() not in stock:
        return "Unknown product."
    return f"We have {stock[product_name.lower()]} {product_name}s in stock."

@tool
def get_price(product_name :str)->str:
    """Get the price of a product. Pass product_name in singular form (e.g. 'keyboard', 'mouse', 'headset')."""
    prices = {
        "keyboard": 80,
        "mouse": 35,
        "headset": 120,
        "monitor": 250
    }

    if product_name.lower() not in prices:
        return "Unknown product."
    return f"The price of {product_name} is ${prices[product_name.lower()]}"

agent=create_agent(
    model="gpt-6-luna",
    system_prompt="You are a helpful gaming shop assistant.You need to check the availability of products in the shop and get the price of them.",
    tools=[check_stock,get_price]
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Do you have any headsets in stock? Also, how much does a keyboard cost?"}
    ]
})
print(response["messages"][-1].text)