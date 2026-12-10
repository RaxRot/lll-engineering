from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

prompt_template=PromptTemplate.from_template("Explain {topic} in simple words. Answer in 2 sentences.")

chain=prompt_template | model | StrOutputParser()

result=chain.invoke({"topic":"Python dictionaries"})

print(result)
print(type(result))