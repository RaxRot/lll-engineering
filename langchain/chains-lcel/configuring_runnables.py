from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableConfig
from langchain_core.tracers.schemas import Run
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

model=ChatOpenAI(model="gpt-6-luna")

prompt=ChatPromptTemplate.from_messages([
    ("user","Tell me a fact about {topic}")
])

parser=StrOutputParser()

base_chain=prompt | model | parser

def my_listener_on_start(run: Run):
    print(f"Listener start for {run.name} with ID {run.id}")
    print(f"Inputs: {run.inputs}")
    print(f"Parent run ID: {run.parent_run_id}")
    print(f"Tags: {run.tags} , Metadata: {run.metadata}")

chain_with_listeners=base_chain.with_listeners(
    on_start=my_listener_on_start
)

my_runnable_configuration=RunnableConfig(
    run_name="Configuration Demo",
    tags=["single_run_tag","demo_invoke"],
    metadata={
        "user_id":"123456789",
        "source":"manual_test",
        "input_topic":"history"
    }
)

per_invoke_result=chain_with_listeners.invoke({"topic":"Roman Empire"},config=my_runnable_configuration)