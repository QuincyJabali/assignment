user_data = {"charlie": 200.00}

def update_balance(username, amount, transaction_type):
    """Updates a user's balance."""
    if username not in user_data:
        return "Error: User not found."
    
    if transaction_type == "deposit":
        user_data[username] += amount
        return f"Deposited ${amount:.2f}. New balance for {username}: ${user_data[username]:.2f}"
    elif transaction_type == "withdraw":
        if amount <= user_data[username]:
            user_data[username] -= amount
            return f"Withdrew ${amount:.2f}. New balance for {username}: ${user_data[username]:.2f}"
        else:
            return "Error: Insufficient funds."
    else:
        return "Error: Invalid transaction type."

# Example usage:
print(update_balance("charlie", 50.00, "deposit"))
print(update_balance("charlie", 25.00, "withdraw"))
print(update_balance("charlie", 500.00, "withdraw")) # Fails due to insufficient funds
