
# Function to create a new account
def create_account(account_id, account_name, industry, region, account_tier):
    newaccount = {
        "account_id": account_id,
        "account_name": account_name,
        "industry": industry,
        "region": region,
        "account_tier": account_tier
    }
    return newaccount




# call the function multiple times to create new accounts and add the record to the dictionary object
def generate_accounts(): 
    accounts = [
        create_account("ACC-1001", "Meridian Industrial", "HiTech", "EMEA", "Strategic"),
        create_account("ACC-1002", "Purplefan Entertainments", "Entertainment", "North America", "Key"),
        create_account("ACC-1003", "BlueDesk Housekeeping", "Service", "EMEA", "Standard"),
        create_account("ACC-1004", "Ringclass Supplements", "Pharma", "APAC", "Strategic"),
        create_account("ACC-1005", "Northbridge Health", "Healthcare", "APAC", "Standard")
    
    
    ]
    return(accounts)



newlyGenAcc=generate_accounts()

# Display account list on console
for account in newlyGenAcc:
    print(account)