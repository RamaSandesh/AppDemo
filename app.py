from typing import Annotated
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.graph.message import add_messages
from llm import get_llm

class MessagesState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

llm=get_llm("gemini-2.5-flash-lite")

def ask_llm(state: MessagesState):
    response=llm.invoke(state["messages"])
    return {"messages":[response]} 

graph=StateGraph(MessagesState)
graph.add_node("ask_llm",ask_llm)
graph.add_edge(START, "ask_llm")
graph.add_edge("ask_llm", END)

graph=graph.compile()

result=graph.invoke(
    {
        "messages":[
            HumanMessage(content="capital of India?")
        ]
    }
)
print(result["messages"][-1].content)