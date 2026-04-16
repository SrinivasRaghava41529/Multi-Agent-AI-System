from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.agents.router import route_query
from src.agents.sql_agent import sql_agent_node
from src.agents.rag_agent import rag_agent_node
from src.agents.forecast_agent import forecast_agent_node # 1. Import it
from src.agents.synthesis import synthesis_node

workflow = StateGraph(AgentState)

workflow.add_node("router", route_query)
workflow.add_node("sql_agent", sql_agent_node)
workflow.add_node("rag_agent", rag_agent_node)
workflow.add_node("forecast_agent", forecast_agent_node) # 2. Add the node
workflow.add_node("synthesis", synthesis_node)

workflow.set_entry_point("router")

def determine_next_node(state: AgentState):
    return state["next_node"]

workflow.add_conditional_edges(
    "router",
    determine_next_node,
    {
        "sql_agent": "sql_agent", 
        "rag_agent": "rag_agent", 
        "forecast_agent": "forecast_agent", # 3. Add the conditional route
        "synthesis": "synthesis"  
    }
)

workflow.add_edge("sql_agent", "synthesis")
workflow.add_edge("rag_agent", "synthesis")
workflow.add_edge("forecast_agent", "synthesis") # 4. Connect to synthesis
workflow.add_edge("synthesis", END)

app = workflow.compile()