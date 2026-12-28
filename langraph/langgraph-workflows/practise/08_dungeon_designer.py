from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class DungeonState(TypedDict):
    user_query:str
    monsters:str
    treasure:str
    traps:str
    final_dungeon:str

#prompt="Create an ancient cursed dungeon beneath an abandoned medieval castle."

def generate_monsters(state:DungeonState)->DungeonState:
    user_query=state["user_query"]
    prompt=f"Create a 3 monsters for {user_query}"
    result=llm.invoke(prompt).content
    return {"monsters":result}

def generate_treasures(state:DungeonState)->DungeonState:
    user_query=state["user_query"]
    prompt=f"Create 3 treasures for {user_query}"
    result=llm.invoke(prompt).content
    return {"treasure":result}

def generate_traps(state:DungeonState)->DungeonState:
    user_query=state["user_query"]
    prompt=f"Create 3 traps for {user_query}"
    result=llm.invoke(prompt).content
    return {"traps":result}

def aggregate_dungeon(state:DungeonState)->DungeonState:
    monsters=state["monsters"]
    treasure=state["treasure"]
    traps=state["traps"]
    final_dungeon=f"Final dungeon: {monsters} {treasure} {traps}"
    return {"final_dungeon":final_dungeon}

builder=StateGraph(DungeonState)
builder.add_node("generate_monsters",generate_monsters)
builder.add_node("generate_treasures",generate_treasures)
builder.add_node("generate_traps",generate_traps)
builder.add_node("aggregate_dungeon",aggregate_dungeon)

builder.add_edge(START,"generate_monsters")
builder.add_edge(START,"generate_treasures")
builder.add_edge(START,"generate_traps")
builder.add_edge(["generate_monsters","generate_treasures","generate_traps"],"aggregate_dungeon")
builder.add_edge("aggregate_dungeon",END)

agent=builder.compile()

initial_state={"user_query":"Create an ancient cursed dungeon beneath an abandoned medieval castle."}
result=agent.invoke(initial_state)
print(result)
print(result["final_dungeon"])
