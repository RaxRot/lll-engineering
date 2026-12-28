from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal
from pydantic import BaseModel, Field

load_dotenv()

class VeterinaryState(TypedDict):
    customer_query:str
    category:str
    response:str

class QueryClassification(BaseModel):
    category:Literal["nutrition","pricing","appointment"]

llm=ChatOpenAI(model="gpt-6-luna")

def classify_query(state: VeterinaryState):
    prompt = f"""
    Classify the customer query into one category:

    nutrition: questions about pet food and feeding.
    pricing: questions about prices and service costs.
    appointment: questions about scheduling visits.

    Query: {state['customer_query']}
    """
    classifier = llm.with_structured_output(QueryClassification)
    result = classifier.invoke(prompt)
    return {"category": result.category}

def handle_nutrition(state: VeterinaryState):
    prompt = f"""
    You are a pet nutrition assistant.
    Provide general nutrition advice for pets.
    Do not diagnose diseases or prescribe treatment.

    Query: {state['customer_query']}
    """
    response = llm.invoke(prompt).content
    return {"response": response}

def handle_pricing(state: VeterinaryState):
    prompt = f"""
    You are a veterinary clinic pricing assistant.
    Explain the costs of veterinary services.
    Do not invent prices. If prices are unknown,
    recommend contacting the clinic.

    Query: {state['customer_query']}
    """
    response = llm.invoke(prompt).content
    return {"response": response}

def handle_appointment(state: VeterinaryState):
    prompt = f"""
    You are a veterinary clinic receptionist.
    Explain how to schedule an appointment.
    Do not confirm bookings or invent availability.

    Query: {state['customer_query']}
    """
    response = llm.invoke(prompt).content
    return {"response": response}

def route_query(state: VeterinaryState):
    if state["category"] == "nutrition":
        return "handle_nutrition"
    elif state["category"] == "pricing":
        return "handle_pricing"
    elif state["category"] == "appointment":
        return "handle_appointment"
    else:
        raise ValueError("Invalid category")


builder = StateGraph(VeterinaryState)

# Register nodes
builder.add_node(classify_query)
builder.add_node(handle_nutrition)
builder.add_node(handle_pricing)
builder.add_node(handle_appointment)

# Entry point
builder.add_edge(START, "classify_query")

# Routing
builder.add_conditional_edges( "classify_query", route_query)

# Finish
builder.add_edge("handle_nutrition", END)
builder.add_edge("handle_pricing", END)
builder.add_edge("handle_appointment", END)

graph = builder.compile()

result = graph.invoke({
    "customer_query": "How much does vaccination cost?"
})

print("Query:", result["customer_query"])
print("Category:", result["category"])
print("Response:", result["response"])
