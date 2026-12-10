from langchain.tools import tool

@tool
def calculate_ticket_total(destination: str, quantity: int) -> str:
    """Calculate the total ticket price for a given destination and quantity."""
    ticket_prices={
        "paris": 120,
        "berlin": 90,
        "rome": 150,
    }
    if quantity<=0:
        return "Please enter a valid quantity."

    if destination.lower() not in ticket_prices:
        return f"Sorry, we do not sell tickets to {destination}."

    total_price=ticket_prices[destination.lower()]*quantity
    return f"The total ticket price for {quantity} tickets to {destination} is ${total_price}."

result1=calculate_ticket_total.invoke({
    "destination":"paris",
    "quantity":3
})

result2=calculate_ticket_total.invoke({
    "destination":"berlin",
    "quantity":0
})
print(result1)
print(result2)