from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class Zombie(BaseModel):
    name:str=Field(description="Name of the zombie")
    description:str=Field(description="Description of the zombie")
    health:int=Field(ge=50,le=500,description="Health of the zombie")
    speed:int=Field(ge=1,le=10,description="Speed of the zombie")
    infection_risk:int=Field(ge=0,le=100,description="Infection risk of the zombie")
    abilities:list[str]=Field(description="Abilities of the zombie",min_length=2,max_length=4)
    weakness:str=Field(description="Weakness of the zombie")

class ZombieGenerator(BaseModel):
    zombies:list[Zombie]=Field(description="List of zombies generated",min_length=3,max_length=3)

llm_with_structured_output=llm.with_structured_output(ZombieGenerator)

prompt="Create a 3 zombies with the following attributes: name, description, health, speed, infection risk, abilities, and weakness."

result=llm_with_structured_output.invoke(prompt)

for zombie in result:
    print(zombie)