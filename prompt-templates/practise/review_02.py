from langchain_core.prompts import ChatPromptTemplate,FewShotChatMessagePromptTemplate

example_formatter=ChatPromptTemplate.from_messages([
    ("user","{input}"),
    ("ai","{output}")
])

example_set=[
    {"input":"Apple","output":"Red"},
    {"input":"Banana","output":"Yellow"},
    {"input":"Orange","output":"Orange"}
]

few_shot_template=FewShotChatMessagePromptTemplate(example_prompt=example_formatter,examples=example_set)

chat_prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    few_shot_template,
    ("user","{user_input}")
])

prompt=chat_prompt.invoke({"user_input":"Peach"})
print(prompt)