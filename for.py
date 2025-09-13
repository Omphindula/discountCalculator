def calculate_discount(price, discount_percent):
    # Convert percentage to decimal
    discount_rate = discount_percent / 100

    # Check if discount is 20% or higher
    if discount_rate >= 0.20:
        final_price = price - (price * discount_rate)
        print("Apply the discount!!")
    else:
        final_price = price
        print("Original price:", price)

    return final_price


# Get user input
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

# Calculate and print final price
final_price = calculate_discount(price, discount_percent)
print("Final price after discount:", final_price)
