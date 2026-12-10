from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

prompt_template = PromptTemplate.from_template(
    "Explain {topic} in simple words."
)

chain=prompt_template | str
result=chain.invoke({"topic":"Python"})
print(result)
print(type(result))