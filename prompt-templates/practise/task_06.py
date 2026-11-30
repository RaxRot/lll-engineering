from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate

example_formatter=PromptTemplate.from_template("English: {english} | Spanish: {spanish}")

example_set = [
    {"english":"cat","spanish":"gato"},
    {"english":"dog","spanish":"perro"}
]

few_shot_template=FewShotPromptTemplate(example_prompt=example_formatter,examples=example_set,suffix="English: {word}")
print(few_shot_template.invoke({"word":"dog"}))