from typing import TypedDict
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class MonsterEvaluation(BaseModel):
    score:int=Field(description="Score of the monster",ge=1,le=10)
    feedback:str=Field(description="Feedback for the monster")

evaluator=llm.with_structured_output(MonsterEvaluation)

class MonsterState(TypedDict):
    user_query:str
    monster:str
    score:int
    feedback:str
    attempts: int

def generate_monster(state:MonsterState):
    user_query=state["user_query"]
    monster=state["monster"]
    feedback=state["feedback"]
    prompt = f"""Create a monster {user_query} based on the following feedback: {feedback} and previous monster: {monster}
"""
    result=llm.invoke(prompt).content
    return {
        "monster":result,
        "attempts":state["attempts"]+1
    }

def evaluate_monster(state:MonsterState):
    user_query=state["user_query"]
    monster=state["monster"]
    prompt = f"""Evaluate the monster {user_query} based on the previous monster: {monster}"""
    result=evaluator.invoke(prompt)
    score=result.score
    feedback=result.feedback
    return {
        "score":score,
        "feedback":feedback
    }

def route_monster(state:MonsterState):
    if state["score"]>=8:
        return END
    elif state["attempts"]>=3:
        return END
    else:
        return "generate_monster"

builder=StateGraph(MonsterState)
builder.add_node(generate_monster)
builder.add_node(evaluate_monster)

builder.add_edge(START,"generate_monster")
builder.add_edge("generate_monster","evaluate_monster")
builder.add_conditional_edges("evaluate_monster",route_monster)

agent=builder.compile()

initial_state = {
    "user_query": "Create a monster that can kill a dragon",
    "monster": "",
    "score": 0,
    "feedback": "",
    "attempts": 0
}
result=agent.invoke(initial_state)
print(result)
