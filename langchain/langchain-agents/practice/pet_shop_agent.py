from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

@tool
def check_pet_stock(product_name: str, quantity: int) -> str:
    """Check pet stock availability.
    ALWAYS normalize `product_name` to one of these exact keys: 'dog_food', 'cat_food', 'toy'.
    Map synonyms and phrases like 'dog food', 'food for dog', 'dog_food' -> 'dog_food';
    'cat food', 'food for cat' -> 'cat_food'; 'toys' -> 'toy'.
    """
    stock={
        "dog_food": 12,
        "cat_food": 8,
        "toy":15
    }
    if quantity <= 0:
        return "Quantity must be greater than zero."

    stock_quantity=stock.get(product_name.lower())

    if stock_quantity is None:
        return f"I'm sorry, I don't have any {product_name} in stock."
    if stock_quantity<quantity:
        return f"I'm sorry, we only have {stock_quantity} {product_name}s in stock."

    return f"We have {stock_quantity} {product_name}s in stock."

@tool
def get_pet_price(product_name: str) -> str:
    """Get the price of a pet product.
    ALWAYS normalize `product_name` to one of these exact keys: 'dog_food', 'cat_food', 'toy'.
    Map synonyms and phrases like 'dog food', 'food for dog', 'dog_food' -> 'dog_food';
    'cat food', 'food for cat' -> 'cat_food'; 'toys' -> 'toy'.
    """
    prices={
        "dog_food": 30,
        "cat_food": 25,
        "toy": 10,
    }
    price=prices.get(product_name.lower())

    if price is None:
        return f"I'm sorry, we don't sell {product_name}."
    return f"The price of {product_name} is ${price}."

system_prompt="""You are a helpful assistant for a pet shop."""
model="gpt-6-luna"

agent=create_agent(
    model=model,
    tools=[check_pet_stock,get_pet_price],
    system_prompt=system_prompt
)

result=agent.invoke({
    "messages":[
        {"role":"user","content":"How much does a toy cost?"}
    ]
})
print(result["messages"][-1].text)
print(result["messages"])