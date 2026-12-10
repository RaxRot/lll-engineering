# Create the agent
from langchain.agents import create_agent

# Create Python tools
from langchain.tools import tool

# Create middleware for handling tool errors
from langchain.agents.middleware import wrap_tool_call

# Access information about the tool call
from langchain.tools.tool_node import ToolCallRequest

# Return the tool result or error to the agent
from langchain.messages import ToolMessage

# Load environment variables from .env
from dotenv import load_dotenv

load_dotenv()

@tool
def check_age(age: int) -> str:
    """Check if a person is old enough to drive."""
    if age < 18:
        raise ValueError("User must be at least 18.")
    else:
        return "Access allowed."

@wrap_tool_call
def handle_tool_errors(request:ToolCallRequest,handler) -> ToolMessage:
    try:
        return handler(request)
    except ValueError as e:
        print("ERROR HANDLER WORKED!")
        return ToolMessage(content=str(e),tool_call_id=request.tool_call["id"])

agent=create_agent(
    model="gpt-6-luna",
    tools=[check_age],
    middleware=[handle_tool_errors],
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"I'm 15 years old. Please check if I meet the minimum age of 18."}
    ]
})
print(response["messages"][-1].text)