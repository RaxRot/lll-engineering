from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from dotenv import load_dotenv
load_dotenv()

class OverAllState(TypedDict):
    topic:str
    instagram_post:str
    twitter_post:str
    linkedin_post:str
    final_output:str

llm=ChatOpenAI(model="gpt-6-luna")

def generate_instagram(state:OverAllState)->OverAllState:
    """Generate instagram post with emojis and hashtags"""
    print("Instagram generation started")
    prompt=f"Generate an instagram post about {state['topic']}. Use emojis and hashtags. 100-150 words. With emojis and hashtags."
    instagram_post=llm.invoke(prompt).content
    print("Instagram generation completed")
    return {"instagram_post":instagram_post}

def generate_twitter(state:OverAllState)->OverAllState:
    """Generate twitter post with emojis and hashtags"""
    print("Twitter generation started")
    prompt=f"Generate a twitter post about {state['topic']}.50 words maximum!No emojis or hashtags.It should be a funny post."
    twitter_post=llm.invoke(prompt).content
    print("Twitter generation completed")
    return {"twitter_post":twitter_post}

def generate_linkedin(state:OverAllState)->OverAllState:
    """Generate linkedin post with emojis and hashtags"""
    print("Linkedin generation started")
    prompt=f"Generate a linkedin post about {state['topic']}.100 words maximum!No emojis or hashtags.It should be a professional post."
    linkedin_post=llm.invoke(prompt).content
    print("Linkedin generation completed")
    return {"linkedin_post":linkedin_post}

def aggregate_posts(state:OverAllState)->OverAllState:

    print("Aggregation started")
    final_output=f"Instagram post: {state['instagram_post']}\nTwitter post: {state['twitter_post']}\nLinkedin post: {state['linkedin_post']}"
    print("Aggregation completed")
    return {"final_output":final_output}

builder=StateGraph(OverAllState)
builder.add_node("generate_instagram",generate_instagram)
builder.add_node("generate_twitter",generate_twitter)
builder.add_node("generate_linkedin",generate_linkedin)
builder.add_node("aggregate_posts",aggregate_posts)

builder.add_edge(START,"generate_instagram")
builder.add_edge(START,"generate_twitter")
builder.add_edge(START,"generate_linkedin")

builder.add_edge(
    ["generate_instagram", "generate_twitter", "generate_linkedin"],
    "aggregate_posts"
)

graph=builder.compile()

initial_state={
    "topic":"AI"
}
final_state=graph.invoke(initial_state)
print(final_state)