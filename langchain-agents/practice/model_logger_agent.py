from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)
from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()


@wrap_model_call
def log_model_call(request: ModelRequest, handler) -> ModelResponse:
    new_request = request.override(model=request.model)
    response = handler(new_request)
    return response


agent = create_agent(
    "gpt-6-luna",
    [],
    middleware=[log_model_call])

response=agent.invoke({
    "messages": [
        {"role":"user","content":"Say hello in one short sentence."}
    ]
})
print(response["messages"][-1].text)
