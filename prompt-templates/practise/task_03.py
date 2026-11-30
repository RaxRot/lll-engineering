from langchain_core.prompts import ChatPromptTemplate

messages=[
    ("system","You are a helpful translator.Always translate answer in {language}."),
    ("user","{text}")
]

chat_prompt_template=ChatPromptTemplate(messages)

prompt=chat_prompt_template.invoke({
    "text":"I love programming",
    "language":"Spanish"
})

print(prompt)
