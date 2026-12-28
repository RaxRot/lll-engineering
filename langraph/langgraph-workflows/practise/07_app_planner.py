from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class AppState(TypedDict):
    user_query:str
    front_end:str
    back_end:str
    database:str
    final_plan:str

def generate_frontend(state:AppState)->AppState:
    user_query=state["user_query"]
    prompt=f"Chose frontend framework for {user_query}"
    result=llm.invoke(prompt).content
    return {"front_end":result}

def generate_backend(state:AppState)->AppState:
    user_query=state["user_query"]
    prompt=f"Chose backend framework for {user_query}"
    result=llm.invoke(prompt).content
    return {"back_end":result}

def generate_database(state:AppState)->AppState:
    user_query=state["user_query"]
    prompt=f"Chose database for {user_query}"
    result=llm.invoke(prompt).content
    return {"database":result}

def aggregate_plan(state:AppState)->AppState:
    front_end=state["front_end"]
    back_end=state["back_end"]
    database=state["database"]
    final_plan=f"Final plan: {front_end} {back_end} {database}"
    return {"final_plan":final_plan}

builder=StateGraph(AppState)

builder.add_node("generate_frontend",generate_frontend)
builder.add_node("generate_backend",generate_backend)
builder.add_node("generate_database",generate_database)
builder.add_node("aggregate_plan",aggregate_plan)

builder.add_edge(START, "generate_frontend")
builder.add_edge(START, "generate_backend")
builder.add_edge(START, "generate_database")
#гарантирует что перейдет только как 3 залупы выполнились!
builder.add_edge(
    ["generate_frontend", "generate_backend", "generate_database"],
    "aggregate_plan"
)
builder.add_edge("aggregate_plan", END)

graph=builder.compile()
initial_state={"user_query":"Lets create our social media app"}
final_state=graph.invoke(initial_state)
print(final_state)






