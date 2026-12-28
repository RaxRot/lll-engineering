from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from dotenv import load_dotenv
load_dotenv()

@tool
def get_weather(city: str) -> str:
    """Get the weather in a given city."""
    weather_data={
        "New York":"Sunny",
        "London":"Cloudy",
        "Paris":"Rainy"
    }
    weather_info=weather_data.get(city,"Weather not available")
    return weather_info

@tool
def calculate_tip(total: float, tip_percentage: float) -> float:
    """Calculate the tip amount."""
    total_with_tip=total*(1+tip_percentage/100)
    return total_with_tip

llm=ChatOpenAI(model="gpt-6-luna")
llm_with_tools=llm.bind_tools([get_weather,calculate_tip])

weather_prompt="What is the weather in London?"
tip_prompt="Calculate the tip on a 100 dollar order. The tip percentage is 15%."

response=llm_with_tools.invoke(weather_prompt)
print(response.content)

response=llm_with_tools.invoke(tip_prompt)
print(response.content)
