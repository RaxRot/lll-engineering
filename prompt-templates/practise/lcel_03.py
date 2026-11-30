from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

prompt_template=PromptTemplate.from_template("Explain {topic} in simple words and briefly.")

chain=prompt_template | model

result=chain.invoke({"topic":"AI"})
print(result.content)
