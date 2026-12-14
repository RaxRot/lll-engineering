from langgraph.graph import StateGraph,START,END
from typing import TypedDict, Annotated, List
from langgraph.graph.message import add_messages
from pydantic import BaseModel,Field
from langchain_core.messages import BaseMessage

#Nodes
def node_a(state):
    print("Executing Node A")
    return {
        "messages":["Step A Completed"],
        "step_count":1
    }

def node_b(state):
    print("Executing Node B")

    if isinstance(state,dict):
        step_count=state["step_count"]
    else:
        step_count=state.step_count

    print(f"Current Step Count: {step_count}")

    return {
        "messages":["Step B Completed"],
        "step_count":1
    }

def build_and_run_graph(state_schema,initial_state):
    print("Building and running Graph")

    graph=StateGraph(state_schema)

    graph.add_node("node_a",node_a)
    graph.add_node("node_b",node_b)

    graph.add_edge(START,"node_a")
    graph.add_edge("node_a","node_b")
    graph.add_edge("node_b",END)

    agent=graph.compile()

    final_state=agent.invoke(initial_state)
    print("Final State\n")
    print(final_state)
    print("-"*50)


def create_dict_state():
    return {
        "messages":[],
        "step_count":0,
        "private_data":None
    }

#build_and_run_graph(dict,create_dict_state())

#using type dict

def custom_add(current:int,new:int)->int:
    return current+new

class TypeDictState(TypedDict):
    messages:Annotated[List[str],add_messages]
    step_count:Annotated[int,custom_add]
    private_data:str

#build_and_run_graph(TypeDictState,{"messages":[],"step_count":0,"private_data":None})

class PydanticState(BaseModel):
    messages:Annotated[List[BaseMessage],add_messages] = Field(default_factory=list)
    step_count:Annotated[int,custom_add] = Field(default=0)
    private_data:str = None

build_and_run_graph(PydanticState,PydanticState())