from langchain_core.tools import tool
import sqlite3
import json

@tool
def execute_sql_query(query: str) -> str:
    """
    Executes a SQL query against the company's 'sales' database.
    
    CRITICAL SCHEMA AND DATA DICTIONARY:
    - total_bill (FLOAT): The total cost of the meal.
    - tip (FLOAT): The tip amount.
    - sex (TEXT): Gender of the payer. Allowed values: 'Male', 'Female'.
    - smoker (TEXT): Is the party a smoker? Allowed values: 'Yes', 'No'.
    - day (TEXT): Day of the week. Allowed values: 'Thur', 'Fri', 'Sat', 'Sun'.
    - time (TEXT): Time of day. Allowed values: 'Lunch', 'Dinner'.
    - size (INTEGER): Number of people in the party.
    
    IMPORTANT TRANSLATION RULE: If the user asks for a day like "Sunday", 
    you MUST use the abbreviation "Sun" in your SQL query.
    
    Args:
        query (str): The strictly valid SQLite query to execute.
    """
    print(f"\n[Tool Execution] Running SQL Query: {query}")
    
    try:
        conn = sqlite3.connect("enterprise.db")
        conn.row_factory = sqlite3.Row 
        cursor = conn.cursor()

        forbidden_keywords = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "GRANT"]
        if any(keyword in query.upper() for keyword in forbidden_keywords):
         return json.dumps({
             "status": "error", 
             "message": "Security Alert: Destructive SQL operations are strictly prohibited."
         })
        
        cursor.execute(query)
        rows = cursor.fetchall()
        
        results = [dict(row) for row in rows]
        conn.close()
        
        return json.dumps({"status": "success", "data": results})
        
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

db_tools_list = [execute_sql_query]