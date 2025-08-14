def calculate_discount(price, discount_percentage):
    # creating a function to calculate the discount with paramaeters price and discount_percentage #
    if discount_percentage > 20:
        # creating a condition to check if discount_percentage is greater than 20 
       # if true, the function calculates the discount amt the substracts it from the price #
        discount_amount = (discount_percentage / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
    
    #prompting the user to enter the original price of an item and the discount percentage
    #we are using float to accomodate even the decimal values for price and discount percentage #
price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage: "))

#calcutating the final price after discount using the function #
#done by calling the function with the price and discount_percentage as arguments #
final_price = calculate_discount(price, discount_percentage)
print(f"Final price: {final_price:.2f}")
#displaying the final price after discount with 2 decimal places #

    