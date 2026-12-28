from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class GraphState(TypedDict):
    input:str
    execution_path:list[str]

def node_a(state:GraphState):
    print("Executing node_a")

    new_part=state.get("execution_path",[])+["node_a"]
    return {
        "execution_path":new_part
    }


def node_b(state: GraphState):
    print("Executing node_b")

    new_part=state.get("execution_path",[])+["node_b"]
    return {
        "execution_path": new_part
    }

def node_c(state: GraphState):
    print("Executing node_c")

    new_part=state.get("execution_path",[])+["node_c"]
    return {
        "execution_path": new_part
    }

def node_d(state: GraphState):
    print("Executing node_d")

    new_part=state.get("execution_path",[])+["node_d"]
    return {
        "execution_path": new_part
    }

def should_continue(state: GraphState):
    print("Evaluating conditional edge")
    if "go_to_c" in state["input"]:
        print("--> Going to node_c")
        return "node_c"
    else:
        print("--> Going to node_d")
        return "node_d"

graph=StateGraph(GraphState)
graph.add_node("node_a",node_a)
graph.add_node("node_b",node_b)
graph.add_node("node_c",node_c)
graph.add_node("node_d",node_d)

graph.add_edge(START,"node_a")
graph.add_edge("node_a","node_b")

graph.add_conditional_edges("node_b",should_continue)
graph.add_edge("node_c",END)
graph.add_edge("node_d",END)

agent=graph.compile()

initial_state={
    "input":"go_to_c"
}
final_state=agent.invoke(initial_state)
print(final_state)