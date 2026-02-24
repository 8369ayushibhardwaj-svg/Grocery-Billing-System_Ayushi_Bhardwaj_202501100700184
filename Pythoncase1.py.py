# Grocery Store Total Cost Calculator

# 1. Accept price input for 3 items
# We use float() to allow for decimal values (e.g., $10.50)
price1 = float(input("Enter the price of item 1: "))
price2 = float(input("Enter the price of item 2: "))
price3 = float(input("Enter the price of item 3: "))

# 2. Calculate total cost
original_total = price1 + price2 + price3

# Initialize discount variable at zero
discount = 0.0

# 3. Apply 10% discount if total exceeds $50
# The 'if' statement checks the condition specified
if original_total > 50:
    discount = original_total * 0.10

# Calculate final payable amount after subtracting the discount
final_amount = original_total - discount

# 4. Display the results
# We use f-strings with :.2f to format the output to 2 decimal places
print("\n--- Receipt Summary ---")
print(f"Original Total:        ${original_total:.2f}")

if discount > 0:
    print(f"Discount (10% applied): -${discount:.2f}")
else:
    print("Discount (10%):         $0.00 (Not applicable)")

print(f"Final Payable Amount:  ${final_amount:.2f}")
print("-----------------------")