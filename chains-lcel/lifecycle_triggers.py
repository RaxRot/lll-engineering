from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.tracers.schemas import Run
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# Create the AI model
model = ChatOpenAI(model="gpt-6-luna")

# Create the prompt
prompt = ChatPromptTemplate.from_messages([
    ("user", "Give me a very short, simple fact about {topic}")
])

# Build the chain
chain = prompt | model | StrOutputParser()


# Listener called when the chain starts
def on_start_listener(run: Run):
    print("--- CHAIN STARTED ---")
    print("Name:", run.name)
    print("Run ID:", run.id)
    print("Inputs:", run.inputs)


# Listener called when the chain finishes successfully
def on_end_listener(run: Run):
    print("--- CHAIN FINISHED ---")
    print("Outputs:", run.outputs)


# Listener called when the chain fails
def on_error_listener(run: Run):
    print("--- CHAIN ERROR ---")
    print("Error:", run.error)


# Attach the listeners to the chain
chain_with_listeners = chain.with_listeners(
    on_start=on_start_listener,
    on_end=on_end_listener,
    on_error=on_error_listener
)

# Run the chain
result = chain_with_listeners.invoke({"topic": "Python"})

# Print the final answer
print("Final answer:", result)