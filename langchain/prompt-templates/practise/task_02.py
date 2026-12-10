from langchain_core.prompts import PromptTemplate

prompt_template=PromptTemplate.from_template("Give me 3 interesting facts about {animal} in {language}.")

prompt1=prompt_template.invoke({"animal":"Cat","language":"English"})
prompt2=prompt_template.format(animal="Dog",language="German")

print(prompt1)
print(type(prompt1))
print(prompt2)
print(type(prompt2))