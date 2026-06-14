from langgraph.graph import StateGraph, END
from typing import TypedDict
from agents import (
    classifier_agent,
    positive_feedback_handler,
    negative_feedback_handler,
    query_handler_agent
)

class SupportState(TypedDict):
    user_message: str
    customer_name: str
    intent: str
    response: str

def classify_node(state: SupportState) -> dict:
    intent = classifier_agent(state["user_message"])
    return {"intent": intent}

def positive_node(state: SupportState) -> dict:
    response = positive_feedback_handler(state["customer_name"])
    return {"response": response}

def negative_node(state: SupportState) -> dict:
    response = negative_feedback_handler(state["customer_name"], state["user_message"])
    return {"response": response}

def query_node(state: SupportState) -> dict:
    response = query_handler_agent(state["user_message"])
    return {"response": response}

def route_intent(state: SupportState) -> str:
    return state["intent"]

workflow = StateGraph(SupportState)

workflow.add_node("classify", classify_node)
workflow.add_node("positive_feedback", positive_node)
workflow.add_node("negative_feedback", negative_node)
workflow.add_node("query", query_node)

workflow.set_entry_point("classify")

workflow.add_conditional_edges(
    "classify",
    route_intent,
    {
        "positive_feedback": "positive_feedback",
        "negative_feedback": "negative_feedback",
        "query": "query"
    }
)

workflow.add_edge("positive_feedback", END)
workflow.add_edge("negative_feedback", END)
workflow.add_edge("query", END)

support_graph = workflow.compile()