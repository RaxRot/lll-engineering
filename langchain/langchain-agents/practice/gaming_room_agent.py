from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool

load_dotenv()

rooms = {
    "standard": {"price_per_hour": 10, "available": 5},
    "premium": {"price_per_hour": 20, "available": 2},
    "vip": {"price_per_hour": 40, "available": 0}
}

@tool
def check_room_availability(room_type: str)->str:
    """Check availability of a room type."""
    if room_type.lower() not in rooms:
        return "Unknown room type."
    return f"We have {rooms[room_type.lower()]['available']} {room_type} rooms available."

@tool
def calculate_booking_cost(room_type: str, hours: int)->str:
    """Calculate the cost of booking a room for a given number of hours."""
    if room_type.lower() not in rooms:
        return "Unknown room type."
    if hours <= 0:
        return "Hours must be positive."
    return f"The cost of booking a {room_type} room for {hours} hours is ${rooms[room_type.lower()]['price_per_hour'] * hours}."

agent=create_agent(
    model="gpt-6-luna",
    system_prompt="You are a helpful gaming room assistant.You need to check the availability of rooms and calculate the cost of booking them.",
    tools=[check_room_availability,calculate_booking_cost]
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Are there any premium rooms available? How much would it cost to book one for 3 hours?"}
    ]
})
print(response["messages"][-1].text)