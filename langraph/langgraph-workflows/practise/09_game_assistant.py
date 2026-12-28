from typing import TypedDict, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class GameState(TypedDict):
    user_query:str
    category:str
    response:str

class QueryClassification(BaseModel):
    category: Literal["weapon", "monster", "quest"] = Field(description="Chose 1")

classifier=llm.with_structured_output(QueryClassification)

def classify_query(state:GameState):
    user_query=state["user_query"]
    prompt = f"Classify this player request: {user_query}"
    category=classifier.invoke(prompt).category
    return {"category":category}

def handle_weapon(state:GameState):
    user_query=state["user_query"]
    prompt = f"You are an RPG weapon expert. Answer this player request: {user_query}"
    result=llm.invoke(prompt).content
    return {
        "response":result
    }
def handle_monster(state:GameState):
    user_query=state["user_query"]
    prompt = f"You are an RPG monster expert. Answer this player request: {user_query}"
    result=llm.invoke(prompt).content
    return {
        "response":result
    }
def handle_quest(state:GameState):
    user_query=state["user_query"]
    prompt = f"You are an RPG quest designer. Answer this player request: {user_query}"
    result=llm.invoke(prompt).content
    return {
        "response":result
    }

def route_query(state:GameState):
    if state["category"]=="weapon":
        return "handle_weapon"
    elif state["category"]=="monster":
        return "handle_monster"
    elif state["category"]=="quest":
        return "handle_quest"
    else:
        raise ValueError("Invalid category")

builder=StateGraph(GameState)
builder.add_node(classify_query)
builder.add_node(handle_weapon)
builder.add_node(handle_monster)
builder.add_node(handle_quest)

builder.add_edge(START,"classify_query")
builder.add_conditional_edges("classify_query", route_query)
builder.add_edge("handle_weapon",END)
builder.add_edge("handle_monster",END)
builder.add_edge("handle_quest",END)

agent=builder.compile()

initial_state = {
    "user_query": "What is the best sword for a warrior?"
}

final_state=agent.invoke(initial_state)
print(final_state)

