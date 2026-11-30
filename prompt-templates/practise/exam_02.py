from langchain_core.prompts import ChatPromptTemplate,FewShotChatMessagePromptTemplate

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")


example_formatter=ChatPromptTemplate.from_messages([
    ("user","{input}"),
    ("assistant","{output}")
])

example_set=[
    {"input":"My password doesn't work","output":"account"},
    {"input":"The app keeps crashing","output":"technical"},
    {"input":"I was charged twice","output":"billing"}
]

few_shot_template=FewShotChatMessagePromptTemplate(example_prompt=example_formatter,examples=example_set)

chat_prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    few_shot_template,
    ("user","{user_input}")
])

prompt=chat_prompt.invoke({"user_input":"My order hasn't arrived yet."})
response = model.invoke(prompt)
print(response.content)