"""
Module: 
    vector_store.py

Description:
    Abstracts ChromaDB operations
    Provides provider-agnostic interface for storing and searching documents
Author:
    Gayatri Anne

Created:
    03-Jul-2026

Usage:
    Imported by ingest.py and query.py
   
"""

import chromadb

def get_collection(collection_name="accounts"):
    client=chromadb.PersistentClient(path="data/chroma_db")
    return client.get_or_create_collection(name=collection_name)

def store_documents(collection, ids, documents):
    collection.add(ids=ids, documents=documents)

def search_documents(collection, query_text, n_results=3):
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
    return results


