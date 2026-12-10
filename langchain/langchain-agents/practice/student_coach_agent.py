from dotenv import load_dotenv
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime

load_dotenv()

@dataclass
class StudentContext:
    name:str
    level:str
    topic:str

student=StudentContext(name="Max",level="beginner",topic="python")

@tool
def get_student_profile(runtime:ToolRuntime[StudentContext]) -> str:
    """Get the current student's complete learning profile."""
    name=runtime.context.name
    level=runtime.context.level
    topic=runtime.context.topic
    return f"The student's name is {name}, their learning level is {level}, and their learning topic is {topic}."

@tool
def recommend_study_task(runtime:ToolRuntime[StudentContext]) -> str:
    """Recommend a study task based on the student's learning level and topic."""
    level=runtime.context.level
    if level=="beginner":
        return "Learn about Python."
    else:
        return "Learn about data structures and algorithms."

agent=create_agent(
    model="gpt-6-luna",
    system_prompt="You are a helpful student coach.",
    tools=[get_student_profile,recommend_study_task],
    context_schema=StudentContext
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"What is my name, and what should I study today?"}
    ]
},context=student)

print(response["messages"][-1].text)
