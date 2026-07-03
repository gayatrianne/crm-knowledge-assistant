"""
Module: 
    ingest.py

Description:
    Loads customer account data from a CSV file, converts each account record into a natural language sentence, stores the generated sentences as documents in ChromaDB using the corresponding account ID as a reference, and displays the total number of documents successfully stored.
Author:
    Gayatri Anne

Created:
    03-Jul-2026

Usage:
    Run directly to ingest CRM data into ChromaDB vector store
   
"""

import chromadb
from data_loader import load_accounts

def ingest_accounts(filepath):
    accounts=load_accounts(filepath)
    client=chromadb.PersistentClient(path="data/chroma_db")
    collection=client.get_or_create_collection(name="accounts")
    for account in accounts:
        sentence = f"{account['account_name']} ({account['account_id']}) is a {account['account_tier']} account in the {account['industry']} industry, based in the {account['region']} region"
        collection.add(ids=[account['account_id']], documents=[sentence])
    print(f"Ingested {collection.count()} documents into the ChromaDB")

if __name__ == "__main__":
    ingest_accounts("data/raw/accounts.csv")