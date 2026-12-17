from orders import (
    get_orders,
    create_order,
    add_order_item,
    get_order_details,
    update_order_status
)

create_order(1)

details = get_order_details(4)
orders = get_orders()
print(orders)
print(details)






