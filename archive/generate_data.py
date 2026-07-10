from data_loader import load_accounts
from load_sample_accounts import generate_accounts
import os


if __name__ == "__main__":
    # Use CSV if available, otherwise, fallback to hardcoded data
    if os.path.exists("data/raw/accounts.csv"):
        imported_accounts = load_accounts("data/raw/accounts.csv")
    else:
        imported_accounts = generate_accounts()

    # Display imported accounts on console
    
    for account in imported_accounts:
        print(account)

