from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class WorldState(TypedDict):
    user_query:str
    world:str
    population:str
    history:str

def generate_world(state:WorldState):
    query=state["user_query"]
    prompt = f"""
    You are a world builder.{query}
    """
    result=llm.invoke(prompt).content
    return {"world":result}

def generate_population(state:WorldState):
   our_world=state["world"]
   prompt=f"""We have a world called {our_world}.Generate a population for it."""
   result=llm.invoke(prompt).content
   return {"population":result}

def generate_history(state:WorldState):
    our_world=state["world"]
    our_population=state["population"]
    prompt=f"""We have a world called {our_world} and a population of {our_population}.Generate a history for it."""
    result=llm.invoke(prompt).content
    return {"history":result}

builder=StateGraph(WorldState)

builder.add_node("generate_world",generate_world)
builder.add_node("generate_population",generate_population)
builder.add_node("generate_history",generate_history)

builder.add_edge(START,"generate_world")
builder.add_edge("generate_world","generate_population")
builder.add_edge("generate_population","generate_history")
builder.add_edge("generate_history",END)

graph=builder.compile()

initial_state={"user_query":"What is the history of the world called Earth?"}
final_state=graph.invoke(initial_state)
print(final_state)