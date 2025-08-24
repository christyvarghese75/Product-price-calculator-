#PRODUCT PRICE CALCULATOR

# inputing values
original_price=float(input("Enter the original price :"))
discount_percentage=float(input("Enter the discount percentage: "))

#percentage formula
discount_price=discount_percentage/100*original_price

#reducing the price
final_price=original_price- discount_price

#printing final price
print(f"Final price after {discount_percentage}% discount : {final_price}")