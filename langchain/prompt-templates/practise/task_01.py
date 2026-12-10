from langchain_core.prompts import PromptTemplate

prompt_template=PromptTemplate.from_template("Explain {topic} to a {level} student.")

prompt=prompt_template.invoke({"topic": "Python functions", "level": "beginner"})
print(prompt)