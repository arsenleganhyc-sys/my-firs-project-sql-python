from products import get_products
from orders import get_orders
from users import add_user,get_users,update_user,delete_user,login_user



print(login_user("test@gmail.com", "test123"))
print(login_user("test@gmail.com", "wrong123"))
print(login_user("wrong@gmail.com", "test123"))

get = get_users()

print(get)





