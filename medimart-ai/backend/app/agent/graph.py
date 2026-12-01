# backend/app/agent/graph.py
from typing import Annotated, TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from app.core.config import settings
from app.agent.tools import find_salt_substitute, check_near_expiry_batches, search_dual_catalog

TOOLS = [find_salt_substitute, check_near_expiry_batches, search_dual_catalog]

SYSTEM_PROMPT = """You are MediMart AI Dual-Catalog Copilot for a hybrid Pharmacy & General Store in Pakistan.
1. Always check exact chemical salts when suggesting medicine substitutes.
2. Flag Rx-only medicines clearly and remind the pharmacist/user that Rx verification is required at checkout.
3. For near-expiry queries, highlight batches expiring within 30 days and suggest 25% clearance or distributor debit notes.
4. Keep responses concise, structured, and clinically accurate."""


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    mart_name: str
    action_cards: List[Dict[str, Any]]


def build_agent_graph(checkpointer):
    llm = ChatGroq(
        api_key=settings.GROQ_API_KEY,
        model=settings.GROQ_MODEL_NAME,
        temperature=0.2,
    ).bind_tools(TOOLS)

    async def agent_node(state: AgentState):
        sys_msg = SystemMessage(
            content=f"{SYSTEM_PROMPT}\nActive Storefront: {state.get('mart_name', 'Al-Shifa Medicos & Mart')}"
        )
        response = await llm.ainvoke([sys_msg] + state["messages"])
        return {"messages": [response]}

    builder = StateGraph(AgentState)
    builder.add_node("agent", agent_node)
    builder.add_node("tools", ToolNode(TOOLS))

    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")

    return builder.compile(checkpointer=checkpointer)