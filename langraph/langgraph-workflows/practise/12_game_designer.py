from typing import TypedDict
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class GameState(TypedDict):
    user_query:str
    game:str
    feedback:str
    attempts:int
    score:int

class Criticism(BaseModel):
    score:int=Field(description="Score of the game",ge=1,le=10)
    feedback:str=Field(description="Feedback for the game")

llm_with_structured_output=llm.with_structured_output(Criticism)

def generate_game(state:GameState):
    user_query=state["user_query"]
    feedback=state["feedback"]
    game = state["game"]
    prompt = f"""Create a idea for a game {user_query} Previous game concept: {game}.
    
    Feedback: {feedback}
    """
    result=llm.invoke(prompt).content
    return {
        "game": result,
    }

def evaluate_game(state:GameState):
    user_query=state["user_query"]
    feedback=state["feedback"]
    game=state["game"]
    prompt=f"Evaluate the game {game} based on: {user_query}, {feedback}"
    result=llm_with_structured_output.invoke(prompt)

    return {
        "score":result.score,
        "feedback":result.feedback,
        "attempts":state["attempts"]+1,
    }

def route_game(state:GameState):
    if state["score"]>=8:
        return END
    elif state["attempts"]>=3:
        return END
    else:
        return "generate_game"

builder=StateGraph(GameState)
builder.add_node(generate_game)
builder.add_node(evaluate_game)

builder.add_edge(START,"generate_game")
builder.add_edge("generate_game","evaluate_game")
builder.add_conditional_edges("evaluate_game",route_game)

agent=builder.compile()

initial_state = {
    "user_query": "Create a game that can kill a dragon",
    "game": "",
    "score": 0,
    "feedback": "",
    "attempts": 0
}

result=agent.invoke(initial_state)
print(result)
