from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import ChatPromptTemplate

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

chat_prompt_template=ChatPromptTemplate.from_messages([
    ("user","Write one short sentence about {topic}.")
])

chain=chat_prompt_template | model | StrOutputParser()
final_chain=chain | RunnableLambda(lambda x: x+ " 🚀")

result=final_chain.invoke({"topic":"Python"})
print(result)