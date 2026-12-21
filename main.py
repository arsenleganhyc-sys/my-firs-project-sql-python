from products import get_products,add_product,update_product,delete_product
from orders import get_orders,create_order,add_order_item,get_order_details,update_order_status,get_order_total
from users import add_user,get_users,update_user,delete_user,login_user

def main():
    print("=== STORE MANAGEMENT SYSTEM ===")

    print("Users:")
    print(get_users())

    print("Products:")
    print(get_products())

    print("Orders:")
    print(get_orders())


if __name__ == "__main__":
    main()




