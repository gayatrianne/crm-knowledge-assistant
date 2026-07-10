"""
Module: 
    account_model.py

Description:
    Creates a dictionary which holds customer data as provided in the input parameters

Impact if modified:
    Changes to field names or structure will affect
    data_loader.py, ingest.py and any downstream
    module that reads account dictionaries


Author:
    Gayatri Anne

Created:
    02-Jul-2026

Usage:
    Imported by generate_data.py
"""

def create_account(account_id, account_name, industry, region, account_tier):
    newaccount = {
        "account_id": account_id,
        "account_name": account_name,
        "industry": industry,
        "region": region,
        "account_tier": account_tier
    }
    return newaccount