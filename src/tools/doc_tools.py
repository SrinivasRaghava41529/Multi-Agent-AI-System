from langchain_core.tools import tool
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import json

# Initialize the connection to our local Vector DB
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3}) # Retrieve top 3 most relevant chunks

@tool
def search_company_documents(query: str) -> str:
    """
    Searches the company's internal strategy, policy, and unstructured document database.
    Use this tool whenever the user asks about textual information, guidelines, 
    strategies, or anything not found in a SQL database.
    
    Args:
        query (str): The search query to look for in the documents.
    """
    print(f"\n[Tool Execution] Searching Documents for: '{query}'")
    
    try:
        # Retrieve the relevant document chunks
        docs = retriever.invoke(query)
        
        if not docs:
            return "No relevant information found in the documents."
            
        # Format the retrieved text so the LLM can easily read it
        formatted_results = []
        for i, doc in enumerate(docs):
            source = doc.metadata.get("source", "Unknown Document")
            formatted_results.append(f"--- Document {i+1} (Source: {source}) ---\n{doc.page_content}\n")
            
        return "\n".join(formatted_results)
        
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

doc_tools_list = [search_company_documents]