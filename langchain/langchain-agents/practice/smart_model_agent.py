from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)
from langchain.agents import create_agent

from langchain.tools import tool,ToolRuntime
from dataclasses import dataclass

from dotenv import load_dotenv
load_dotenv()

@dataclass
class ModelContext:
    difficulty: str

model_context=ModelContext(difficulty="simple")

@wrap_model_call
def chosen_model(request: ModelRequest, handler) -> ModelResponse:
    difficulty=request.runtime.context.difficulty
    if difficulty == "simple":
        return handler(request.override(model="gpt-6-luna"))
    else:
        return handler(request.override(model="gpt-4-turbo"))

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
    middleware=[chosen_model],
    context_schema=ModelContext
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"What is the meaning of life?"}
    ]
},context=model_context)
print(response["messages"][-1].text)

