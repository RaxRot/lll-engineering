from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

@tool
def get_weapon_damage(weapon_name: str)->str:
    """Get damage of weapon"""
    weapons={
        "sword":10,
        "axe":15,
        "spear":20,
    }
    damage=weapons.get(weapon_name,"Weapon not found")
    return str(damage)

@tool
def get_weapon_price(weapon_name:str)->str:
    """Get weapon price"""
    weapons={
        "sword":100,
        "axe":200,
        "spear":300,
    }
    price=weapons.get(weapon_name,"Weapons not found")
    return str(price)

llm_with_tools=llm.bind_tools([get_weapon_damage,get_weapon_price])
prompt="What is the damage of a sword?"
result=llm_with_tools.invoke(prompt)
print(result.content)