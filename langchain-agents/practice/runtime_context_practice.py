from dataclasses import dataclass
from langchain.tools import tool, ToolRuntime

from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()

@dataclass
class StudentContext:
    name:str
    level:str
    topic:str

context=StudentContext(name="Max",level="beginner",topic="python")

@tool
def get_student_topic(runtime: ToolRuntime[StudentContext]) -> str:
    """Get the current student's learning topic."""
    return runtime.context.topic
model="gpt-6-luna"
system_prompt="You are a helpful tutor.Use get_student_topic to find out what the student is learning."

@tool
def get_student_level(runtime:ToolRuntime[StudentContext]) -> str:
    """Get the current student's learning level."""
    return runtime.context.level

@tool
def get_student_profile(runtime: ToolRuntime[StudentContext]) -> str:
    """Get the current student's complete learning profile."""
    name=runtime.context.name
    level=runtime.context.level
    topic=runtime.context.topic
    return f"The student's name is {name}, their learning level is {level}, and their learning topic is {topic}."

agent = create_agent(
    model=model,
    tools=[get_student_topic,get_student_level,get_student_profile],
    system_prompt=system_prompt,
    context_schema=StudentContext
)

result=agent.invoke({
    "messages":[
        {"role": "user", "content": "What is my complete student profile?"}
    ]
},context=context)


print(result["messages"][-1].text)
