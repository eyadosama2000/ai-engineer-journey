def calculate_fee(amount, fee_percentage):
    return (amount * fee_percentage) / 100


def main():
    # Get user inputs
    amount = float(input("Enter the amount in EGP: "))
    fee_percentage = float(input("Enter the fee percentage: "))


    fee = calculate_fee(amount, fee_percentage)
    total_amount = amount + fee

      # Display results to 2 decimal places
    print(f"Transaction Amount: {amount:,.2f} EGP")
    print(f"Fee Percentage: {fee_percentage}%")
    print(f"Calculated Fee: {fee:,.2f} EGP")
    print(f"Total Amount: {total_amount:,.2f} EGP")



main()


