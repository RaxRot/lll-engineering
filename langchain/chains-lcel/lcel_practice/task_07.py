from langchain_core.runnables import RunnableLambda

plus_ten=RunnableLambda(lambda x: x+10)

paralel=plus_ten|{
    "multiply_by_two":RunnableLambda(lambda x: x*2),
    "minus_five":RunnableLambda(lambda x: x-5),
}
print(paralel.invoke(3))