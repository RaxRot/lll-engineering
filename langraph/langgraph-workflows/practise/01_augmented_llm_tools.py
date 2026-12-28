from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()


@tool
def get_planet_temperature(planet: str) -> str:
    """Get the temperature of a given planet."""
    planet_data = {
        "Mercury": 340,
        "Venus": 460,
        "Earth": 20,
    }
    result=planet_data.get(planet, "Temperature data not available")
    return str(result)

@tool
def calculate_travel_time(origin: str, destination: str) -> str:
    """Calculate the travel time between two cities."""
    travel_time_data = {
        ("New York", "London"): 10,
        ("New York", "Paris"): 20,
        ("Paris", "London"): 30,
    }
    travel_time = travel_time_data.get((origin, destination), "Travel time data not available")
    return str(travel_time)

llm=ChatOpenAI(model="gpt-6-luna")
llm_with_tools=llm.bind_tools([get_planet_temperature,calculate_travel_time])
result=llm_with_tools.invoke("What is the temperature of Earth?")
print(result.tool_calls)
