from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from typing import Literal

load_dotenv()

class CandidateReport(BaseModel):
    name: str=Field(description="The name of the candidate")
    role:str=Field(description="The role of the candidate")
    experience_years:int=Field(description="The number of years of experience in the role")
    skills: list[str]=Field(description="List of skills the candidate has")
    level:Literal["junior","mid","senior"]

agent=create_agent(
    model="gpt-6-luna",
    tools=[],
    response_format=ToolStrategy(CandidateReport)
)

response=agent.invoke({
    "messages":[
        {"role":"user","content":"Alex is a Python Developer with 2 years of experience. His skills are Python, FastAPI, and PostgreSQL."}
    ]
})
print(response["structured_response"])
