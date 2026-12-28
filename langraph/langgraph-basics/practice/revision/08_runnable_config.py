from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.runnables import RunnableConfig

class UserState(TypedDict):
    name:str
    result:str

def greet_user(state:UserState,config:RunnableConfig):
   thread_id=config["configurable"]["thread_id"]
   result=f"Hello {state['name']}. You are in thread {thread_id}"
   return {"result":result}

graph=StateGraph(UserState)
graph.add_node("greet_user",greet_user)
graph.add_edge(START,"greet_user")
graph.add_edge("greet_user",END)
agent=graph.compile()

my_config=RunnableConfig(configurable={"thread_id":1})
final_state=agent.invoke({"name":"John"},config=my_config)
print(final_state)