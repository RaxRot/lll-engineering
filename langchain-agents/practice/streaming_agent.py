from dotenv import load_dotenv
from langchain.agents import create_agent
load_dotenv()

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
)

for message_chunk, metadata in agent.stream(
    {
        "messages": [
            {
                "role": "user",
                "content": "Explain what an AI agent is in three short sentences."
            }
        ]
    },
    stream_mode="messages",
):
    if message_chunk.text:
        print(message_chunk.text, end="", flush=True)