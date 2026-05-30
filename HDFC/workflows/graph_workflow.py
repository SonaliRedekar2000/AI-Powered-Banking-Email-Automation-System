from langgraph.graph import StateGraph, END

from workflows.state import AgentState

from agents.email_agent import email_agent
from agents.intent_agent import intent_agent
from agents.entity_agent import entity_agent
from agents.validation_agent import validation_agent
from agents.api_agent import api_agent
from agents.response_agent import response_agent


workflow = StateGraph(AgentState)

workflow.add_node("email_agent", email_agent)
workflow.add_node("intent_agent", intent_agent)
workflow.add_node("entity_agent", entity_agent)
workflow.add_node("validation_agent", validation_agent)
workflow.add_node("api_agent", api_agent)
workflow.add_node("response_agent", response_agent)

workflow.set_entry_point("email_agent")

workflow.add_edge("email_agent", "intent_agent")
workflow.add_edge("intent_agent", "entity_agent")
workflow.add_edge("entity_agent", "validation_agent")
workflow.add_edge("validation_agent", "api_agent")
workflow.add_edge("api_agent", "response_agent")
workflow.add_edge("response_agent", END)

graph = workflow.compile()