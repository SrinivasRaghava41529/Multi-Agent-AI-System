import os
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

def ingest_documents():
    print("1. Loading PDFs from the 'data' directory...")
    # Load all PDFs from the data folder
    loader = PyPDFDirectoryLoader("data")
    docs = loader.load()
    
    if not docs:
        print("Error: No PDFs found in the 'data' folder. Please add some and try again.")
        return

    print(f"Loaded {len(docs)} pages. Splitting text into chunks...")
    
    # Split the documents into smaller chunks
    # chunk_size=1000 means ~1000 characters per block.
    # chunk_overlap=200 ensures sentences at the edge aren't cut in half without context.
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    
    print(f"Created {len(splits)} text chunks. Generating embeddings and saving to ChromaDB...")
    
    # We use an open-source, local embedding model (runs completely on your CPU for free)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Create the Vector Database and save it to a local folder called 'chroma_db'
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory="./chroma_db"
    )
    
    print("Success! Your documents are now embedded and stored in the local vector database.")

if __name__ == "__main__":
    ingest_documents()