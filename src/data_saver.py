"""
Module: 
    data_saver.py

Description:
    Receives input data as a list of dictionaries and serialises 
    its contents into a JSON file identified by the supplied 
    file name or file path
Author:
    Gayatri Anne

Created:
    02-Jul-2026

Usage:
    Imported by generate_data.py
"""
import json
import os

def save_to_file(data, filename):
    os.makedirs("data/raw", exist_ok=True)
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)