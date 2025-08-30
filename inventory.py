
store_dict = {
    "laptop":{"price":120,"quantity":5},
    "headphones":{"price":150,"quantity":10},
    "mouse":{"price":40,"quantity":20}
}
to_execute = True
def start():
    while to_execute:
        print('''
        1.Add products.
        2.Update stock.
        3.Sell product.
        4.Display inventory.
        5.Display most-expensive product.
        6.Total_potential sales.
        7.Exit
        ''')
        user_choice = int(input("Enter your choice: "))
 
        implementation(user_choice)

def implementation(user_choice):
    if user_choice == 1:

        name = input("Enter the product name: ").strip().lower()
        price = float(input("Enter price: "))
        quantity = int(input("Quantity: "))
        add_product(store_dict,name,price,quantity)

    elif user_choice == 2:
        name = input("Enter product name to update: ").strip().lower()
        quantity = int(input("Enter the quantity to be updated: "))
        action = int(input("enter '1' to add or '2' to deduct: "))
        update_stock(store_dict,name,quantity,action)

    elif user_choice == 3:
        name = input("Enter name of product to sell: ")
        quantity = int(input("Enter the quantity of product to sell: "))
        sell_product(store_dict,name,quantity)

    elif user_choice == 4:
        display_inventory(store_dict)

    elif user_choice == 5 :
        most_expensive_product(store_dict)

    elif user_choice == 6:
        total_potential_sale(store_dict)

    elif user_choice == 7:
        terminate()
     
    else:
        return "Invalid option"

def add_product(store_dict,name,price,quantity):
    if name   in store_dict:
        print(f"error ,{name.capitalize()} already exist in store")
    else:
        if not name.strip() or len(name.strip()) < 2:
            print("product name cannot be empty and less than 3")
        elif price <= 0 or quantity <= 0:
            print("price and quantity must be greater than 0")
        else:

            store_dict[name] ={"price":price,"quantity":quantity}
            print(f"{name} succesfully addeda")
            print(store_dict)
        
    

def update_stock(store_dict,name,quantity,action):
    if name in store_dict:
        store_dict[name]["quantity"] += quantity
        print(f"The updated version is: {store_dict}")
        if quantity <= 0:
            print("quantity cannot be negative ")
        else:
            if action == 1:
                store_dict[name]["quantity"] += quantity
                print(f"stock for {name.capitalize()} updated to {store_dict[name]['quantity']}")
            elif action == 2:
                if quantity > store_dict[name]["quantity"]:
                    print("quantity exceeds available quantity")
                else:
                    store_dict[name]["quantity"] -= quantity
                    print(f"stock for {name.capitalize()} updated to {quantity}")
            else:
                print("invalid choice")
    else:
        print(f"{name.capitalize()} not in store_dict")

            

def sell_product(store_dict,name,quantity):
    if name in store_dict:
        if quantity < 1:
            print("Quantity must be greater than zero")
        elif quantity <= store_dict[name]["quantity"]:
            store_dict[name]["quantity"] -= quantity
            total = store_dict[name]["price"] * quantity
            print(f"sold {quantity} x {name.capitalize()} successful")
            print(f"the total price to be paid for {quantity} of {name.capitalize()} is {total:.2f}")
    else:
        print(f"{name.capitalize()} not in store_dict")

def display_inventory(store_dict):
    for product_name,product_data in store_dict.items():
        print(f"name :{product_name.capitalize()}: price:{product_data['price']:.2f},quantity:{product_data['quantity']}")
   

def most_expensive_product(store_dict):
    highest_price = 0
    most_expensive = None
    if len(store_dict) != 0:
        for product_name,product_data in store_dict.items():
            if product_data['price'] > highest_price:
                highest_price = product_data['price']
                most_expensive = [product_name,product_data]
        if most_expensive:
            print(f"the most expensive product in the dictionary is: '{most_expensive[0]}':{most_expensive[1]}")
        else:
            print("No product in store_dict")

def total_potential_sale(store_dict):
    total = 0
    for total_value in store_dict.values():
        total +=  total_value['price'] * total_value['quantity']
    print(total)

def terminate():
    print("Terminating session")
    print("Goodbye")
    exit()
start()
