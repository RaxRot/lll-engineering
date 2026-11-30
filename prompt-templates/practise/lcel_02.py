from langchain_core.prompts import PromptTemplate

prompt_template=PromptTemplate.from_template("Write a short poem about {animal}.")

chain=prompt_template | str

result=chain.invoke({"animal":"Cat"})

print(result)
print(type(result))