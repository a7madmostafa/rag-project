import os
import glob
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv

# LangChain imports
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# Load env variables
load_dotenv(override=True)

# Constants
MODEL = "gpt-4.1-nano"
BASE_DIR = Path(__file__).parent
DB_NAME = BASE_DIR / "vector_db"
KNOWLEDGE_BASE = BASE_DIR / "airline_customer_knowledge_base"

# Embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")


# --- 1️⃣ Markdown Documents ---
def fetch_markdown_documents():
    documents = []
    md_folders = glob.glob(str(KNOWLEDGE_BASE / "*"))

    for folder in md_folders:
        doc_type = os.path.basename(folder)
        loader = DirectoryLoader(
            folder,
            glob="**/*.md",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"}
        )
        folder_docs = loader.load()
        for doc in folder_docs:
            doc.metadata["doc_type"] = doc_type
            documents.append(doc)

    return documents


# --- 2️⃣ CSV Documents as Semantic Text ---
def fetch_csv_documents():
    documents = []
    csv_files = glob.glob(str(KNOWLEDGE_BASE / "**/*.csv"), recursive=True)
    dfs = {Path(f).stem: pd.read_csv(f) for f in csv_files}

    # --- 1. FLIGHTS: Unified Data Merge ---
    if "routes" in dfs:
        # We start with routes as our 'Source of Truth'
        flights = dfs["routes"]
        
        # Left join ensures we keep EVERY route even if schedule/fare is missing
        if "schedules" in dfs:
            flights = flights.merge(dfs["schedules"], on="flight_number", how="left")
        if "fares" in dfs:
            flights = flights.merge(dfs["fares"], on="flight_number", how="left")

        for _, row in flights.iterrows():
            # Build the string piece by piece to handle NaNs gracefully
            parts = [f"Flight {row['flight_number']} goes from {row.get('origin', 'Unknown')} to {row.get('destination', 'Unknown')}."]
            
            if pd.notnull(row.get('departure')):
                parts.append(f"It departs at {row['departure']} and arrives at {row['arrival']}.")
            
            if pd.notnull(row.get('price_USD')):
                parts.append(f"The {row.get('class', 'standard')} fare is {row['price_USD']} USD.")
            
            text = " ".join(parts)
            documents.append(Document(page_content=text, metadata={"doc_type": "flight_info", "source": "flights_master"}))
        
        # Cleanup processed keys
        for k in ["routes", "schedules", "fares"]: dfs.pop(k, None)

    # --- 2. HOTELS: Unified Data Merge ---
    if "hotels" in dfs:
        hotels = dfs["hotels"]
        if "rates" in dfs:
            hotels = hotels.merge(dfs["rates"], on="hotel_name", how="left")
            
        for _, row in hotels.iterrows():
            parts = [f"{row['hotel_name']} in {row.get('city', 'various locations')} is a {row.get('category', 'partner')} hotel."]
            
            if pd.notnull(row.get('room_type')):
                parts.append(f"Room type {row['room_type']} is available for {row.get('price_per_night_USD', 'N/A')} USD per night.")
                
            text = " ".join(parts)
            documents.append(Document(page_content=text, metadata={"doc_type": "hotel_info", "source": "hotels_master"}))
            
        for k in ["hotels", "rates"]: dfs.pop(k, None)

    # --- 3. STANDALONE & FALLBACK ---
    for file_name, df in dfs.items():
        # Process the remaining specialized files (FAQs, Members, etc.)
        for _, row in df.iterrows():
            if file_name == "faqs":
                text = f"FAQ: {row['question']} Answer: {row['answer']}."
            elif file_name == "members":
                text = f"Member {row['member_id']} is {row['tier']} tier with {row['points_balance']} points."
            else:
                # Generic fallback for any other CSV
                text = " | ".join([f"{c.replace('_', ' ').title()}: {v}" for c, v in row.items() if pd.notnull(v)])
            
            documents.append(Document(page_content=text, metadata={"doc_type": "structured", "source": file_name}))

    return documents


# --- 3️⃣ Combine Markdown + CSV ---
def fetch_all_documents():
    return fetch_markdown_documents() + fetch_csv_documents()

# --- 4️⃣ Text Chunking ---
def create_chunks(documents):
    # Protect ALL structured data from being sliced
    structured_types = ["structured", "flight_info", "hotel_info"]
    
    md_docs = [d for d in documents if d.metadata.get("doc_type") not in structured_types]
    csv_docs = [d for d in documents if d.metadata.get("doc_type") in structured_types]
    print(f"{len(md_docs)} markdown documents and {len(csv_docs)} CSV documents")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = text_splitter.split_documents(md_docs)
    
    return chunks + csv_docs
    

# --- 5️⃣ Create & Persist Embeddings ---
def create_embeddings(chunks):
    # Delete old collection if exists
    if os.path.exists(DB_NAME):
        Chroma(persist_directory=str(DB_NAME), embedding_function=embeddings).delete_collection()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(DB_NAME)
    )

    # Stats
    collection = vectorstore._collection
    count = collection.count()
    sample_embedding = collection.get(limit=1, include=["embeddings"])["embeddings"][0]
    dimensions = len(sample_embedding)
    print(f"There are {count:,} vectors with {dimensions:,} dimensions in the vector store")

    return vectorstore


# --- 6️⃣ Run Ingestion ---
if __name__ == "__main__":
    documents = fetch_all_documents()
    print(f"Fetched {len(documents)} documents")

    chunks = create_chunks(documents)
    print(f"Created {len(chunks)} chunks")

    create_embeddings(chunks)
    print("Ingestion complete ✅")
