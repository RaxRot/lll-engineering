from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

class SpaceMission(BaseModel):
    """Details about a space mission"""
    mission_name: str = Field(description="The name of the mission")
    destination: str = Field(description="The destination of the mission")
    crew_size: int = Field(description="The size of the crew")
    duration_days: int = Field(description="The duration of the mission in days")
    objectives: list[str] = Field(description="List of objectives of the mission")
    risks: list[str] = Field(description="List of risks associated with the mission")
    summary: str = Field(description="A summary of the mission")

llm = ChatOpenAI(model="gpt-6-luna")
structured_llm = llm.with_structured_output(SpaceMission)

prompt_text="Mission Red Horizon will send 6 astronauts to Mars for 180 days. The crew will collect soil samples, search for water, and test new habitats. Major risks include radiation, equipment failure, and dust storms."
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that extracts structured data from space missions."),
    ("user","Extract structured details from {prompt_text}"),
])
chain = prompt | structured_llm
result = chain.invoke({"prompt_text":prompt_text})
print(result)