from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool,ToolRuntime
from dataclasses import dataclass

@dataclass
class CareerContext:
    name:str
    profession:str
    experience_years:int
    main_skill:str

career_context=CareerContext(name="Alex",profession="Python Developer",experience_years=2,main_skill="FastAPI")

@tool
def get_career_experience(runtime:ToolRuntime[CareerContext]) -> str:
    """Get the current career experience of the user."""
    return f"The user has {runtime.context.experience_years} years of experience in {runtime.context.profession}."

@tool
def get_main_skill(runtime:ToolRuntime[CareerContext]) -> str:
    """Get the main skill of the user."""
    return f"The user's main skill is {runtime.context.main_skill}."

model="gpt-6-luna"
system_prompt="You are a helpful career agent."

agent=create_agent(
    model=model,
    tools=[get_career_experience,get_main_skill],
    system_prompt=system_prompt,
    context_schema=CareerContext
)

result=agent.invoke({
    "messages":[
        {"role":"user","content":"What is my profession, how many years of experience do I have, and what is my main skill?"}
    ]
},context=career_context)
print(result["messages"][-1].text)