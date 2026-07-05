"""
Module: 
    llm_client.py

Description:
    Abstracts LLM API calls
    Provides provider-agnostic interface for generating answers
Author:
    Gayatri Anne

Created:
    03-Jul-2026

Usage:
    Imported by query.py
   
"""

import anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def get_answer(question, context):
    prompt=f"""You are AskTeena, a helpful CRM assistant.
    Use the following CRM data to answer the question.
    CRM Data:
    {context}

    Question:
    {question}

    Answer:"""

    message=client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
        )


    return message.content[0].text