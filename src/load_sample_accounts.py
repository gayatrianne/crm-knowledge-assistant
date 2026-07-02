"""
Module: 
    load_sample_accounts.py

Description:
    Generates sample customer accounts, adds them to a dictionary object, and returns the populated dictionary for further processing
Author:
    Gayatri Anne

Created:
    02-Jul-2026

Usage:
    Imported by generate_data.py
"""
from account_model import create_account

def generate_accounts(): 
    accounts = [
        create_account("ACC-1001", "Meridian Industrial", "HiTech", "EMEA", "Strategic"),
        create_account("ACC-1002", "Purplefan Entertainments", "Entertainment", "North America", "Key"),
        create_account("ACC-1003", "BlueDesk Housekeeping", "Service", "EMEA", "Standard"),
        create_account("ACC-1004", "Ringclass Supplements", "Pharma", "APAC", "Strategic"),
        create_account("ACC-1005", "Northbridge Health", "Healthcare", "APAC", "Standard")
    ]
    return(accounts)