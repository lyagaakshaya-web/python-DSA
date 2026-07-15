#shopping discout and price
amt = input("enter amount:")
if amt.isdigit():
    amt = int(amt)
    if amt >= 20000:
        discount = amt * 0.2
        print("you got a discount of 20%")
        print("discount amount:", discount)
    elif amt >= 10000:
        discount = amt * 0.15
        print("you got a discount of 10%")
        print("discount amount:", discount)
    elif amt >= 5000:
        print("you got a discount of 5%")
        discount = amt * 0.1
        print("you are not eligible for a discount")

price = amt - discount
print("total amount to be paid:", price)