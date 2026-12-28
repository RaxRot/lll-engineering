from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

class ContentState(TypedDict):
    topic:str
    requirements:str
    draft:str
    fact_check_result:str
    improved_content:str
    final_draft:str

llm=ChatOpenAI(model="gpt-6-luna")

def generate_draft(state:ContentState)->ContentState:
    """Generate initial blog post draft"""

    prompt=f"""Write a 50-word blog post about {state['topic']}.Requirements: {state['requirements']}."""

    draft=llm.invoke(prompt).content

    print("=== STEP 1: Draft generated ===")
    print(draft[:10]+" ...")

    return {"draft":draft}

def fact_check(state:ContentState)->ContentState:
    """Check the draft for accuracy and consistency"""

    prompt=f"""Review the following draft: {state['draft']}. Identify any factual claims that seem questionable. Provide a brief report."""

    fact_check_result=llm.invoke(prompt).content

    print("=== STEP 2: Fact check ===")
    print(fact_check_result[:10]+" ...")

    return {"fact_check_result":fact_check_result}

def improve_content(state:ContentState)->ContentState:
    """Improve the draft based on the fact check"""

    prompt=f"""Here is my text - {state['draft']} Here is fact check - {state['fact_check_result']}. Based on the text and fact check, improve the draft."""

    improved_content=llm.invoke(prompt).content

    print("=== STEP 3: Improve content ===")
    print(improved_content[:10]+" ...")

    return {"improved_content":improved_content}

def format_output(state:ContentState)->ContentState:
    """Format the final draft"""

    prompt=f"""Here is my text - {state['improved_content']}. Format the text to be a blog post."""

    final_draft=llm.invoke(prompt).content

    print("=== STEP 4: Format output ===")
    print(final_draft[:10]+" ...")

    return {"final_draft": final_draft}

builder=StateGraph(ContentState)
builder.add_node("generate_draft",generate_draft)
builder.add_node("fact_check",fact_check)
builder.add_node("improve_content",improve_content)
builder.add_node("format_output",format_output)
builder.add_edge(START,"generate_draft")
builder.add_edge("generate_draft","fact_check")
builder.add_edge("fact_check","improve_content")
builder.add_edge("improve_content","format_output")
builder.add_edge("format_output",END)

agent=builder.compile()

initial_state={
    "topic":"AI Blog Post",
    "requirements":"The blog post should be informative and engaging."
}

final_state=agent.invoke(initial_state)
print(final_state)