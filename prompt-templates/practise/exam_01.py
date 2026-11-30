
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

messages=[
    ("system","You are python teacher.Explain what user wants briefly in {level} level."),
    ("user","What is a variable"),
    ("assistant","A variable is a container for storing data values in memory."),
    ("user","Explain {topic} .")
]

chat_prompt_template=ChatPromptTemplate.from_messages(messages)

prompt=chat_prompt_template.invoke({
    'topic': 'How to create a simple web application using Python and Flask?',
    'level': 'Beginner'
})
