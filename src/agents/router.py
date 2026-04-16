from pydantic import BaseModel, Field
from src.config import llm
from src.state import AgentState

# 1. Define the strict schema we want the LLM to output
class RouteDecision(BaseModel):
    next_node: str = Field(
        description="The next agent to route to. Must be exactly 'sql_agent', 'rag_agent','forecast_agent', or 'synthesis'."
    )
    reasoning: str = Field(
        description="A brief explanation of why this route was chosen."
    )

# 2. Bind the schema to the LLM to force JSON output
structured_llm = llm.with_structured_output(RouteDecision)

def route_query(state: AgentState) -> AgentState:
    """
    Reads the latest user message and decides the next step.
    """
    # Get the last message from the user
    latest_message = state["messages"][-1].content
    
    # Create the system prompt that instructs the router
    system_prompt = f"""You are the Master Router for an enterprise decision-support system.
    Analyze the user's query and decide the appropriate next step.
    
    Rules:
    - If the user asks for past/current financial numbers or metrics, route to 'sql_agent'.
    - If the user asks about strategy, policies, or textual documents, route to 'rag_agent'.
    - If the user asks to predict the future, forecast trends, or project metrics, route to 'forecast_agent'.
    - If the user is just saying hello or the query is complete, route to 'synthesis'.
    
    User Query: {latest_message}
    """
    
    # Ask the LLM to make a decision
    decision = structured_llm.invoke(system_prompt)
    
    print(f"[Router Agent] Decision: Routing to {decision.next_node}. Reason: {decision.reasoning}")
    
    # Update the state's 'next_node' with the LLM's decision
    return {"next_node": decision.next_node}