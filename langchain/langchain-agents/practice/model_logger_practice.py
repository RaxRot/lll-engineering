from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    wrap_model_call,
    ModelRequest,
    ModelResponse,
)

load_dotenv()

@wrap_model_call
def log_model_calls(request: ModelRequest, handler) -> ModelResponse:
    print("BEFORE MODEL CALL")
    response = handler(request)
    print("AFTER MODEL CALL")
    return response

agent=create_agent("gpt-6-luna",tools=[],middleware=[log_model_calls])
response=agent.invoke({
    "messages":[
        {"role":"user","content":"Say hello in one short sentence."}
    ]
})
print(response["messages"][-1].text)