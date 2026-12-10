from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

chat_prompt_template=ChatPromptTemplate.from_messages([
    ("system","You are a python assistant.People send you an error message.You need to explain it"),
    ("user","{error}")
])

chain = chat_prompt_template | model | StrOutputParser()

result=chain.invoke({"error":"TypeError: 'NoneType' object is not subscriptable"})
print(result)

