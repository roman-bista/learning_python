menu={

    'pizza':30,
    'burger':299,
    'coffee':200,
    'salad':333,
    'pasta':398

}
print('welcome to our restaurant.')
print('pizza:\nburger:rs 299\ncoffee:rs 200\nsalad:rs 333\npasta:rs 398')
order_total=0
item1=input("enter name of food u want to order=")
if item1 in menu:
    order_total=order_total+menu[item1]
    print(f"your item {item1} has been added")
else:
    print(f"ordered item is out of stock")
another_order=input("do u want to add another item")
if another_order == "yes":
    print(menu)
    item2=input("another food u want to order")
    if item2 in menu:
        order_total+=menu[item2]
        print("your order has been added")
    else:
        print("out of stock")
        
        print("thank you for choosing us")
print(f"your total payment is{order_total}")