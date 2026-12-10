from dotenv import load_dotenv
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.agents.middleware import dynamic_prompt, ModelRequest

load_dotenv()

@dataclass
class InterviewContext:
    name:str
    role:str
    level:str

alex_context=InterviewContext(name="Alex",role="Junior Python Developer",level="beginner")

@tool
def get_candidate_name(runtime:ToolRuntime[InterviewContext]) -> str:
    """Get the current candidate's name."""
    return runtime.context.name

@dynamic_prompt
def interview_prompt(request:ModelRequest)->str:
    role=request.runtime.context.role
    level=request.runtime.context.level
    if level == "beginner":
        return f"You are a beginner interviewer.Ask easy questions about {role}."
    else:
        return f"You are an expert interviewer.Ask difficult questions about {role}."

agent=create_agent(
    model="gpt-6-luna",
    tools=[get_candidate_name],
    middleware=[interview_prompt],
    context_schema=InterviewContext
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Greet me by my name and ask me one interview question suitable for my level."}
    ]
},context=alex_context)
print(response["messages"][-1].text)