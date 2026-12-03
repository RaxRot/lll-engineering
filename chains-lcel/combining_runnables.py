from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

from langchain_core.output_parsers import StrOutputParser

model=ChatOpenAI(model="gpt-6-luna")

prompt=ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    ("user","Write a short, concise sentence about {topic}.")
])

output_parser=StrOutputParser()

simple_chain=prompt | model | output_parser
result=simple_chain.invoke({"topic":"Python"})
print(result)

print("-"*50)

#Chain to Runnable
combine_chain= simple_chain | (lambda x: x+ " Sosal? Da?")
combine_chain_result=combine_chain.invoke({"topic":"Java"})
print(combine_chain_result)

print("-"*50)

#Chain to Chain
fact_checking_prompt=ChatPromptTemplate.from_messages([
        ("system","Start by quoting the statement. Then, give the reason"),
    ("user","How correct is the following statement: {statement}")
])
checker_chain=fact_checking_prompt | model | output_parser
fact_checking_chain = {"statement": simple_chain} | checker_chain
dual_chain_result=fact_checking_chain.invoke({"topic":"Python "})
print(dual_chain_result)
