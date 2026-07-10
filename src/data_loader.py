"""
Module: 
    data_loader.py

Description:
    Reads data from the CSV file identified by the provided file name or file path and returns 
    a list of dictionaries object containing the parsed CSV data
Author:
    Gayatri Anne

Created:
    02-Jul-2026

Usage:
    Imported by generate_data.py
"""
import pandas as pd
from account_model import create_account

def load_accounts(filename):
    df = pd.read_csv(filename)
    accounts = [] #Declare accounts variable as a list of dictionaries
    for index, row in df.iterrows():
        account = create_account(row["account_id"], row["account_name"], row["industry"], row["region"], row["account_tier"])
        accounts.append(account)
    return accounts  