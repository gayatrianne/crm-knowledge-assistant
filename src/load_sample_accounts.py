"""
Module: 
    load_sample_accounts.py

Description:
    Generates hardcoded sample customer account records 
    and populates a list with account dictionary objects.
    Returns the populated list for further processing.
    Used as a fallback data source when no CSV file 
    is available in the target environment.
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
    return accounts