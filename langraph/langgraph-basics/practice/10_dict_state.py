from langgraph.graph import StateGraph, START, END

initial_state={
    "product": "Laptop",
    "price": 1000.0,
    "stock": 5
}

graph=StateGraph(dict)

def increase_price(state:dict):
    return {
        **state,
        "price":state["price"]*1.1
    }

graph.add_node("increase_price",increase_price)
graph.add_edge(START,"increase_price")
graph.add_edge("increase_price",END)

agent=graph.compile()
final_state=agent.invoke(initial_state)
print(final_state)
