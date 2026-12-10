from langchain.agents.middleware import dynamic_prompt, ModelRequest
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool,ToolRuntime
from dataclasses import dataclass

@dataclass
class InterviewContext:
    name: str
    experience: str
    target_role: str

candidate = InterviewContext(
    name="Alex",
    experience="junior",
    target_role="Python Developer"
)

@dynamic_prompt
def interview_prompt(request: ModelRequest) -> str:
    experience = request.runtime.context.experience
    role = request.runtime.context.target_role

    if experience == "junior":
        return f"You are interviewer Ask easy questions about Python friendly. The candidate is applied for {role} role."
    else:
        return f"You are interviewer Ask difficult questions about Python. The candidate is applied for {role} role."

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
    middleware=[interview_prompt],
    context_schema=InterviewContext
)

result=agent.invoke({
    "messages":[
        {"role":"user","content":"Wsk me one Python interview question suitable for my experience level."}
    ]
},context=candidate)
print(result["messages"][-1].text)
