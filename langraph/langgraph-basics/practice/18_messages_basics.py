from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langgraph.graph.message import add_messages

user_message=HumanMessage(content="What is the capital of France?")
ai_message=AIMessage(content="The capital of France is Paris.")

messages=add_messages(user_message,ai_message)

new_message = HumanMessage(content="What is the capital of Portugal?")
new_messages=add_messages(messages,new_message)

for message in new_messages:
    print(message.content)