from typing import TypedDict, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

class TravelState(TypedDict):
    user_query:str
    category:str
    response:str

class QueryClassification(BaseModel):
    category: Literal["transport", "hotel", "attraction"] = Field(description="Chose 1")

def classify_query(state:TravelState):
    query=state["user_query"]
    prompt = f"Use the following query - {query} to classify it"
    llm_with_output=llm.with_structured_output(QueryClassification)
    result=llm_with_output.invoke(prompt).category
    return {"category":result}

def handle_transport(state:TravelState):
    query=state["user_query"]
    prompt = f"You are a travel agent.Your specialization is Transport. Answer this query: {query}"
    result=llm.invoke(prompt).content
    return {
        "response":result
    }

def handle_hotel(state:TravelState):
    query=state["user_query"]
    prompt = f"You are a travel agent.Your specialization is Hotel. Answer this query: {query}"
    result=llm.invoke(prompt).content
    return {
        "response":result
    }

def handle_attraction(state:TravelState):
    query=state["user_query"]
    prompt = f"You are a travel agent.Your specialization is Attraction. Answer this query: {query}"
    result=llm.invoke(prompt).content
    return {
        "response":result
    }

def route_query(state:TravelState):
    if state["category"]=="transport":
        return "handle_transport"
    elif state["category"]=="hotel":
        return "handle_hotel"
    elif state["category"]=="attraction":
        return "handle_attraction"
    else:
        raise ValueError("Invalid category")

builder=StateGraph(TravelState)
builder.add_node(classify_query)
builder.add_node(handle_transport)
builder.add_node(handle_hotel)
builder.add_node(handle_attraction)

builder.add_edge(START,"classify_query")
builder.add_conditional_edges("classify_query", route_query)
builder.add_edge("handle_transport",END)
builder.add_edge("handle_hotel",END)
builder.add_edge("handle_attraction",END)

agent=builder.compile()

initial_state = {
    "user_query": "What is the best way to get to the airport from London?"
}
final_state=agent.invoke(initial_state)
print(final_state)


