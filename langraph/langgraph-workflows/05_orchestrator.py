import operator

from typing import TypedDict, Annotated
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")


# Structured Output

class TravelTask(BaseModel):
    name: str = Field(description="Name of the travel task")
    description: str = Field(description="Description of the travel task")


class TravelPlan(BaseModel):
    tasks: list[TravelTask] = Field(
        description="List of travel tasks",
        min_length=3,
        max_length=6
    )


planner = llm.with_structured_output(TravelPlan)


# States

class TravelState(TypedDict):
    user_query: str
    tasks: list[TravelTask]
    completed_tasks: Annotated[list[str], operator.add]
    final_plan: str


class WorkerState(TypedDict):
    user_query: str
    task: TravelTask
    completed_tasks: Annotated[list[str], operator.add]


# Orchestrator

def orchestrator(state: TravelState):
    prompt = f"""
    Break down the following travel request into
    3-6 independent planning tasks.

    Travel request:
    {state['user_query']}
    """

    result = planner.invoke(prompt)

    return {
        "tasks": result.tasks
    }


# Dynamic task distribution

def assign_workers(state: TravelState):
    workers = []

    for task in state["tasks"]:
        workers.append(
            Send(
                "worker",
                {
                    "user_query": state["user_query"],
                    "task": task
                }
            )
        )

    return workers


# Worker

def worker(state: WorkerState):
    prompt = f"""
    You are a travel planning specialist.

    Original travel request:
    {state['user_query']}

    Your assigned task:
    {state['task'].name}

    Task description:
    {state['task'].description}

    Complete only your assigned task.
    Provide practical recommendations.
    Do not invent confirmed prices or bookings.
    """

    result = llm.invoke(prompt)

    return {
        "completed_tasks": [
            f"{state['task'].name}\n{result.content}"
        ]
    }


# Synthesizer

def synthesizer(state: TravelState):
    completed_tasks = "\n\n".join(state["completed_tasks"])

    prompt = f"""
    Create a coherent final travel plan.

    Original travel request:
    {state['user_query']}

    Recommendations from travel specialists:
    {completed_tasks}

    Combine the recommendations into one practical plan.
    Respect the user's requirements.
    Highlight information that needs verification.
    """

    result = llm.invoke(prompt)

    return {
        "final_plan": result.content
    }


# Build graph

builder = StateGraph(TravelState)

builder.add_node(orchestrator)
builder.add_node(worker)
builder.add_node(synthesizer)

builder.add_edge(START, "orchestrator")

builder.add_conditional_edges(
    "orchestrator",
    assign_workers,
    ["worker"]
)

builder.add_edge("worker", "synthesizer")
builder.add_edge("synthesizer", END)

graph = builder.compile()


# Run graph

result = graph.invoke({
    "user_query": (
        "Plan a 5-day trip to Japan "
        "for two people with a budget of 2000 euros."
    ),
    "completed_tasks": []
})

print("\nGENERATED TASKS:\n")

for task in result["tasks"]:
    print(task.name)

print("\nCOMPLETED TASKS:\n")

for task in result["completed_tasks"]:
    print(task)
    print("-" * 50)

print("\nFINAL TRAVEL PLAN:\n")
print(result["final_plan"])