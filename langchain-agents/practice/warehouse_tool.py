from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()


@tool
def check_order_availability(product_name: str, quantity: int) -> str:
    """Check product availability in the warehouse.
    Pass product_name in singular form (e.g. 'laptop', 'mouse', 'keyboard')."""

    products={
        "laptop": 4,
        "mouse": 20,
        "keyboard": 10,
    }
    if product_name.lower() not in products:
        return f"Sorry, we do not sell {product_name}."

    if quantity<=0:
        return f"Please enter a valid quantity."

    if not products[product_name.lower()]>=quantity:
        return f"Sorry, we only have {products[product_name.lower()]} {product_name}s in stock.And you want to buy {quantity} {product_name}s."
    return f"We have {products[product_name.lower()]} {product_name}s in stock.You can buy {quantity} {product_name}s."

#CREATE AGENT
agent_model="gpt-6-luna"
system_prompt="You are a helpful shop assistant.You need to check the availability of products in the warehouse."

agent=create_agent(
    model=agent_model,
    tools=[check_order_availability],
    system_prompt=system_prompt
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Can I buy 6 laptops?"}
    ]
})
print(response["messages"][-1].text)
