from typing import TypedDict,Annotated
from operator import add
from langgraph.graph import StateGraph,START,END
from langgraph.types import Send

class OverallState(TypedDict):
    topic:str
    subtopics:list[str]
    research_results:Annotated[list[str],add]
    final_report:str

class ResearchState(TypedDict):
    subtopic:str
    research_results:list[str]

def generate_subtopics(state:OverallState):
    topic=state["topic"]
    topics=[
        f"{topic} - History",
        f"{topic} - Philosophy",
        f"{topic} - Politics",
    ]
    return {
        "subtopics":topics
    }

def research_subtopic(state:ResearchState):
    subtopic=state["subtopic"]
    result=f"Research results for {subtopic} : [detailed results,data,figures...]"
    return {
        "research_results":[result]
    }

def compile_report(state:OverallState):
    results=state["research_results"]
    report=f"---"
    for result in results:
        report+=f"\n{result}"

    return {
        "final_report":report
    }

def continue_to_research(state: OverallState):
    return [
        Send("research_subtopic", {"subtopic": subtopic})
        for subtopic in state["subtopics"]
    ]

builder=StateGraph(OverallState)
builder.add_node(generate_subtopics)
builder.add_node(research_subtopic)
builder.add_node(compile_report)
builder.add_edge(START,"generate_subtopics")
builder.add_conditional_edges(
    "generate_subtopics",
    continue_to_research
)
builder.add_edge("research_subtopic","compile_report")
builder.add_edge("compile_report",END)

graph=builder.compile()

initial_state={
    "topic":"History",
    "subtopics":[],
    "research_results":[],
    "final_report":""
}
final_state=graph.invoke(initial_state)
print(final_state)