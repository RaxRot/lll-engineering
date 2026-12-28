from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class Monster(BaseModel):
    name:str=Field(description="Name of the monster")
    description:str=Field(description="Description of the monster")
    health:int=Field(ge=100,le=1000,description="Health of the monster")
    attack:int=Field(ge=10,le=100,description="Attack of the monster")
    abilities:list[str]=Field(description="Abilities of the monster")
    weakness:str=Field(description="Weakness of the monster")

structured_llm=llm.with_structured_output(Monster)

prompt="Create a terrifying monster for a dark fantasy RPG game."

result=structured_llm.invoke(prompt)
print(result)
print(result.name)
print(result.health)
print(result.attack)