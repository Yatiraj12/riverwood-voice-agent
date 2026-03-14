from langgraph.graph import StateGraph, END
from typing import TypedDict

from app.agents.riverwood_agent import riverwood_agent


class AgentState(TypedDict):
    user_id: str
    query: str
    answer: str


def run_agent(state: AgentState):
    """
    Node that runs the Riverwood agent
    """

    result = riverwood_agent(
        user_id=state["user_id"],
        query=state["query"]
    )

    return {
        "answer": result["answer"]
    }


def build_graph():
    """
    Build LangGraph workflow
    """

    workflow = StateGraph(AgentState)

    workflow.add_node("agent", run_agent)

    workflow.set_entry_point("agent")

    workflow.add_edge("agent", END)

    return workflow.compile()