from langchain_core.prompts import PromptTemplate

prompt_template=PromptTemplate.from_template("Tell me about the {topic} of {country}.")

prompt=prompt_template.batch([
    {"topic":"capital","country":"Japan"},
    {"topic":"history","country":"Italy"},
    {"topic":"culture","country":"Brazil"}
])

print(prompt)
print(prompt_template.input_variables)