from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate

example_formatter=PromptTemplate.from_template("{Fruit} is {Color}.")

example_set = [
    {"Fruit":"Apple","Color":"Red"},
    {"Fruit":"Banana","Color":"Yellow"}
]

prompt=FewShotPromptTemplate(example_prompt=example_formatter,examples=example_set,suffix="{Fruit} is")

print(prompt.invoke({"Fruit":"Apple"}))