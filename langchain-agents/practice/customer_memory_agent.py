from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

memory=InMemorySaver()

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
    checkpointer=memory
)

config = {"configurable": {"thread_id": "chat_1"}}

response=agent.invoke({
    "messages":[
        {"role":"user","content":"My name is Alex."}
    ]
},config=config)
print(response["messages"][-1].content)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"What is my name?"}
    ]
},config=config)
print(response["messages"][-1].content)