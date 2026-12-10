from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool,ToolRuntime
from dataclasses import dataclass

@dataclass
class TravelerContext:
    name:str
    destination:str
    budget:int
    travel_style:str

traveler=TravelerContext(name="Max",destination="Paris",budget=1000,travel_style="adventure")

@tool
def get_destination(runtime:ToolRuntime[TravelerContext]) -> str:
    """Get the current traveler's destination."""
    return runtime.context.destination

@tool
def get_travel_budget(runtime:ToolRuntime[TravelerContext]) -> str:
    """Get the current traveler's budget."""
    return runtime.context.budget

@tool
def get_travel_style(runtime:ToolRuntime[TravelerContext]) -> str:
    """Get the current traveler's travel style."""
    return runtime.context.travel_style

model="gpt-6-luna"
system_prompt="You are a travel agent."

agent=create_agent(
    model=model,
    tools=[get_destination,get_travel_budget,get_travel_style],
    system_prompt=system_prompt,
    context_schema=TravelerContext
)

result=agent.invoke({
    "messages":[
        {"role":"user","content":"What is my destination, budget, and travel style?"}
    ]
},context=traveler)

print(result["messages"][-1].text)