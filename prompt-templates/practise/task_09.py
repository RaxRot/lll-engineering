from langchain_core.prompts import ChatPromptTemplate,FewShotChatMessagePromptTemplate

example_formatter=ChatPromptTemplate.from_messages([
    ("user","{input}"),
    ("ai","{output}")
])

example_set=[
    {"input":"Where is my package?","output":"delivery"},
    {"input":"I want my money back.","output":"refund"},
    {"input":"My account is locked.","output":"account"}
]

few_shot_template=FewShotChatMessagePromptTemplate(example_prompt=example_formatter,examples=example_set)

main_prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    few_shot_template,
    ("user","{user_input}")
])

invoked_prompt=main_prompt.invoke({"user_input":"My order hasn't arrived yet."})
