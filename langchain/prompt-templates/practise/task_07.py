from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate

example_formatter=PromptTemplate.from_template("{text} : {mood}")

example_set = [
    {"text":"I won the lottery!","mood":"happy"},
    {"text":"I lost my keys.","mood":"sad"}
]

prompt=FewShotPromptTemplate(example_prompt=example_formatter,examples=example_set,suffix = "Text: {text} -Mood:")
print(prompt.invoke({"text":"I am feeling happy today"}))