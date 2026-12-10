from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import ChatPromptTemplate

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

prompt1=ChatPromptTemplate.from_template("Write one short factual statement about {topic}.")
chain1=prompt1 | model | StrOutputParser()

prompt2=ChatPromptTemplate.from_template("Explain this statement in one simple sentence: {statement}")
chain2=prompt2 | model | StrOutputParser()

final_chain = {"statement": chain1} | chain2
result = final_chain.invoke({"topic": "Python"})
print(result)
