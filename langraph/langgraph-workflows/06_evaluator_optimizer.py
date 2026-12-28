
from typing import TypedDict
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")


class GameEvaluation(BaseModel):
    score: int = Field(
        description="The score of the game",
        ge=1,
        le=10
    )
    feedback: str


evaluator = llm.with_structured_output(GameEvaluation)


class GameState(TypedDict):
    user_query: str
    game_concept: str
    score: int
    feedback: str
    attempts: int


def generate_game(state: GameState):
    prompt = f"""
    You are a professional game designer.

    User request:
    {state['user_query']}

    Previous game concept:
    {state['game_concept']}

    Feedback:
    {state['feedback']}

    Create a game concept including:
    - Game title
    - Story
    - Gameplay mechanics
    - Atmosphere
    - Unique features

    If a previous concept and feedback exist,
    improve the concept based on the feedback.
    """

    result = llm.invoke(prompt)

    return {
        "game_concept": result.content,
        "attempts": state["attempts"] + 1
    }


def evaluate_game(state: GameState):
    prompt = f"""
    You are a strict professional game design critic.

    User request:
    {state['user_query']}

    Game concept:
    {state['game_concept']}

    Evaluate the concept based on:
    - Originality
    - Gameplay mechanics
    - Atmosphere
    - Story
    - Alignment with the user request

    Give a score from 1 to 10.
    Provide specific feedback for improvement.
    """

    result = evaluator.invoke(prompt)

    print(f"\nAttempt: {state['attempts']}")
    print(f"Score: {result.score}/10")
    print(f"Feedback: {result.feedback}")

    return {
        "score": result.score,
        "feedback": result.feedback
    }


def route_game(state: GameState):
    if state["score"] >= 8:
        return END

    elif state["attempts"] >= 3:
        return END

    else:
        return "generate_game"


builder = StateGraph(GameState)

builder.add_node(generate_game)
builder.add_node(evaluate_game)

builder.add_edge(START, "generate_game")
builder.add_edge("generate_game", "evaluate_game")

builder.add_conditional_edges(
    "evaluate_game",
    route_game
)

graph = builder.compile()


result = graph.invoke({
    "user_query": (
        "Create an open-world survival horror game "
        "set in an abandoned Soviet city."
    ),
    "game_concept": "",
    "score": 0,
    "feedback": "",
    "attempts": 0
})


print("\nFINAL GAME CONCEPT:\n")
print(result["game_concept"])

print(f"\nFinal score: {result['score']}/10")
print(f"Total attempts: {result['attempts']}")

if result["score"] >= 8:
    print("Game concept approved!")
else:
    print("Maximum attempts reached. Quality target not met.")
