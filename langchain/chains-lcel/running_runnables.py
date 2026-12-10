from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

#Demo 1 - Invoke
invoked_prompt="Where is the Eiffel Tower?"

invoked_response=model.invoke(invoked_prompt)

print(f"--- Invoked prompt - {invoked_prompt}")
print(invoked_response.content)
print("=" *50)

#Demo 2 - Batch
batch_prompt=[
    "Is pineapple a fruit or a vegetable?",
    "When was snow white first produced?",
    "Who is the strongest wizard in Harry Potter?"
]

batched_response=model.batch(batch_prompt)

print("--- Batched prompt ----")
for response in batched_response:
    print(response.content)
    print("="*25)

print("=" *50)

#Demo 3 - Streaming
stream_prompt="Explain American Football"
stream_response=model.stream(stream_prompt)

for chunk in stream_response:
    print(chunk.content,end="",flush=True)