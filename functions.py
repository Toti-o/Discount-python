def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price - (discount_percent / 100) * price
    else:
        return price
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)
print("The final price is:", final_price)