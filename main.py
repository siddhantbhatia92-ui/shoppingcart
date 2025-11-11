products_with_price = ["pen", "notebook", "eraser", "calculator", "pencils", "backpack"]
item_price = {
    "pen": 1.50,
    "notebook": 5.00,
    "eraser": 1.00,
    "calculator": 10.00,
    "pencils": 5.00,
    "backpack": 30.00
}
print("The current available products include the following: pen, notebook, eraser, calculator, pencils and a backpack")
user_availability = str(input("Would you like to add products to your shopping cart: "))
while user_availability == "yes":
    user_cart = str(input("What would you like to add to your shoping cart: "))
    print("This product will be added to your cart.")
    user_availability = str(input("Would you like to continue shopping? "))

if user_availability == "no":
    print("thank you for shopping!")

print("Your cart:", user_cart)
print("Your total bill:", item_price[user_cart])
item_removal == int(input("Would you like to remove and item? "))
while item_removal == "yes":
    removed_item = str(input("What item would you like to remove? "))
    print("This item will be removed from your cart.")
    item_removal = str(input("Would you like to remove another item? "))

if item_removal == "no":
    print("No items will be removed.")
