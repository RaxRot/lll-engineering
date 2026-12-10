from langchain.agents.middleware import dynamic_prompt, ModelRequest
from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool,ToolRuntime
from dataclasses import dataclass

@dataclass
class TutorContext:
    name: str
    level: str

student = TutorContext(
    name="Max",
    level="beginner"
)

@dynamic_prompt
def tutor_prompt(request:ModelRequest)->str:

    level=request.runtime.context.level
    if level == "beginner":
        return "You are a beginner tutor.Always answer in simple terms."
    else:
        return "You are a expert tutor.Always answer in complex terms."

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
    middleware=[tutor_prompt],
    context_schema=TutorContext
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Explain what a verb is."}
    ]
},context=student)
print(response["messages"][-1].text)