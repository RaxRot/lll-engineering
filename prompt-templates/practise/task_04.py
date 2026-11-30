from langchain_core.prompts import ChatPromptTemplate


messages=[
    ("system","You are a Python teacher"),
    ("user","What is a Python list?"),
    ("assistant","A list stores multiple items."),
    ("user","Explain {topic} with one example.")
]

chat_prompt_template=ChatPromptTemplate(messages)

prompt=chat_prompt_template.invoke({"topic":"Python dictionaries"})
print(prompt)