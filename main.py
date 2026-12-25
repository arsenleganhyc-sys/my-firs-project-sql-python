from products import get_products,add_product
from orders import create_order,add_order_item,get_order_details,get_order_total
from users import get_users

def main():
    while True:
        print("\n=== STORE MANAGEMENT SYSTEM ===")
        print("1.View products")
        print("2.Add product")
        print("3.View users")
        print("4.Create order")
        print("5.Add product to order")
        print("6.View order details")
        print("7.View order total")
        print("0.Exit")

        try:
            choice = int(input("Choice: "))
        except ValueError:
            input("Invalid input. Press Enter  to continue...")
            continue
        
        try:
            if choice == 1:
                items = get_products()
                print("\n========== PRODUCTS ==========")
                print(f"{'ID':<5}{'NAME':<18}{'PRICE':<12}{'STOCK':<10}")
                print("-" * 45)

                if items is False:
                    print("Database error")
                else:
                    for product_id,name,price,stock in items :
                        print(f"{product_id:<5}{name:<18}{price:<12.2f}{stock:<10}")

                print("=" * 45)

            elif choice == 2:
                name = input("Enter name product: ")
                price = float(input("Enter price product: "))
                stock = int(input("Enter stock product: "))
                if add_product(name,price,stock):
                    print("Product added")
                else:
                    print("Product was not added")

            elif choice == 3:
                user = get_users()

                print("\n========== USERS ==========")
                print(f"{'ID':<5}{'NAME':<18}{'EMAIL':<30}{'CREATED_AT':<20}")
                print("-" * 73)

                if user is False:
                    print("Database error")
                else:
                    for user_id,name,email,created_at in user:
                        print(f"{user_id:<5}{name:<18}{email:<30}{str(created_at or '-'):<20}")

                    print("=" * 73)

            elif choice == 4:
                user_id = int(input("Enter user ID: "))
                if create_order(user_id):
                    print("Order has been created")
                else:
                    print("Order was not created")

            elif choice == 5:
                order = int(input("Enter order id: "))
                product = int(input("Enter product which you want: "))
                quantity = int(input("Enter the quantity of  the item you want"))
                if add_order_item(order,product,quantity):
                    print("Product added")
                else: 
                    print("Product was not added")

            elif choice == 6:
                order_id = int(input("Enter id of order which you want see: "))
                order_info, order_items = get_order_details(order_id)
                if order_info is False:
                    print("Database error")
                elif order_info is None:
                    print("Order not found")
                else:
                    print("\n=== ORDER DETAILS ===")
                    print("Order ID:", order_info[0])
                    print("User ID:", order_info[1])
                    print("Date:", order_info[2])
                    print("Status:", order_info[3])
                    
                    print("\nProducts: ")
                    for product_id,name,quantity,price in order_items:
                        print(f"{product_id} | {name} | {quantity} | {price}")

            elif choice == 7:
                order_id = int(input("Enter id of order which you want see: "))
                total = get_order_total(order_id)

                if total is None:
                    print("Order not found")
                elif total is False:
                    print("Database error")
                elif total == 0:
                    print("Order is empty")
                else:
                    print(total)

            elif choice == 0:
                print("Bye")
                break
            else:
                print("invalid choice")

        except ValueError:
            input("Invalid input. Press Enter  to continue...")
            continue



if __name__ == "__main__":
    main()




