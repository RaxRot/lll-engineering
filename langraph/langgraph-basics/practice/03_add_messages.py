from langgraph.graph.message import add_messages

old_messages=["Hi","How are you?"]
new_messages=["I am fine"]

result=add_messages(old_messages,new_messages)
for message in result:
    print(message.content)