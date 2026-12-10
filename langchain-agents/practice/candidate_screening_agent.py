from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Literal

from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy

load_dotenv()

class CandidateAssessment(BaseModel):
    name: str=Field(description="The name of the candidate")
    role:str=Field(description="The role of the candidate")
    experience_years:int=Field(description="The number of years of experience in the role")
    skills: list[str]=Field(description="List of skills the candidate has")
    level:Literal["junior","mid","senior"]
    eligible:bool=Field(description="Candidate is eligible if he knows Python more then 2 years")

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
    response_format=ToolStrategy(CandidateAssessment)
)
response=agent.invoke({
    "messages":[
        {"role":"user","content":"Alex is a junior Python Developer with 3 years of professional experience. His skills are Python, FastAPI, and PostgreSQL."}
    ]
})
print(response["structured_response"])
print(response["structured_response"].skills)
print(response["structured_response"].eligible)