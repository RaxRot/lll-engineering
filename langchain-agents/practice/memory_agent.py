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

config_alex={"configurable": {"thread_id": "chat_alex"}}
config_max={"configurable": {"thread_id": "chat_max"}}

response1=agent.invoke({
    "messages":[
        {"role":"user","content":"My name is Alex."}
    ]
},config=config)

response2=agent.invoke({
    "messages":[
        {"role":"user","content":"What is my name?"}
    ]
},config=config)
print(response2["messages"][-1].text)