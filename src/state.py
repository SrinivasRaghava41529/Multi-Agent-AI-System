from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
import operator

class AgentState(TypedDict):
    # The 'Annotated' and 'operator.add' ensure that when an agent adds a message, 
    # it appends it to the list rather than overwriting the whole history.
    messages: Annotated[Sequence[BaseMessage], operator.add]
    
    # The router will write the name of the next destination here (e.g., 'sql_agent')
    next_node: str
    
    # A dedicated space for tools to drop raw data (database rows, document text)
    extracted_data: str