#the menu items using dictionary
menu = {
    'Coffee':50,
    'Cake':100,
    'Pizza':300,
    'Coke Bottle':150,
    'Milk Tea':60,
}

#Welcome Message
print("Welcome to Python Restaurant")
print("Coffee: Rs.50\nCake: Rs.100\nPizza: Rs.300\nCocke Bottle: Rs.150\nMilk Tea: Rs.60\n")

order_total = 0

item_1 = input("Enter the Name of the Item that You want to Order? ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your order Item {item_1} has been added to your order")
else:
    print(f"Order item {item_1} Not Available Yet")

another_order = input("Do you want Somthing Else? (Yes/No) ")

if another_order == "Yes":
    item_2 = input("Enter the another Item that You want to Order? ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"The item {item_2} added to the order")
    else:
        print(f"The item {item_2} not available yet")

    print(f"Your Final Bill is {order_total}")
else:
    print(f"Your Final Bill is {order_total}")
