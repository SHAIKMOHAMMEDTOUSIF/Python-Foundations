print("==========================================================")
print("         E - Commerece Order Management System")
print("==========================================================")

# ------------------------------------------------------
# CUSTOMER INFORMATION
# ------------------------------------------------------

customer_id=input("enter the Customer id:").strip().upper()
customer_name=input("enter the customer name:").strip().title()
customer_email=input("enter the customer email:").strip().lower()
customer_phone=input("enter the customer phone number:").strip()
customer_city=input("enter the customer city:").strip().title()
customer_address=input("enter the customer address:").strip()

customer=(
    customer_id,
    customer_name,
    customer_email,
    customer_phone,
    customer_city,
    customer_address
)

print("\n---------------- PRODUCT CATALOG --------------------")

product1 = (
    "P101",
    "Laptop",
    "Electronics",
    "55000"
)

product2 = (
    "P102",
    "Smartphone",
    "Electronics",
    "30000"
)

product3 = (
    "P103",
    "Headphones",
    "Accessories",
    "2500"
)

product4 = (
    "P104",
    "Keyboard",
    "Accessories",
    "1500"
)

products=[product1,product2,product3,product4]

print("\n Available Products")

print(products[0])
print(products[1])
print(products[2])
print(products[3])

# ------------------------------------------------------
# SHOPPING CART
# ------------------------------------------------------

print("\n---------------- SHOPPING CART ----------------------")

cart=[]

cart_item1=input("enter 1st the product ID to add to cart:").strip().upper()
cart.append(cart_item1)

cart_item2=input("enter 2nd the product ID to add to cart: ").strip().upper()
cart.append(cart_item2)

# ------------------------------------------------------
# CART OPERATIONS
# ------------------------------------------------------

print("\n---------------- CART INFORMATION -------------------")

print("1st product:",cart[0])
print("2nd product:",cart[1])

print("total items in cart:",len(cart))

# ------------------------------------------------------
# PAYMENT INFORMATION
# ------------------------------------------------------

print("\n---------------- PAYMENT INFORMATION ----------------")

payment_method=input("enter the payment through (UPI/Card/Cash):").strip().title()

payment_status=input("enter payment status(paid/pending):").strip().title()

payment=(payment_method,payment_status)

# ------------------------------------------------------
# ORDER INFORMATION
# ------------------------------------------------------

print("\n---------------- ORDER INFORMATION ------------------")

order_id=input("enter the Order id:").strip().upper()

order_status="Order Placed"

order = (
    order_id,
    customer_id,
    cart,
    payment_method,
    payment_status,
    order_status
)

orders = []

orders.append(order)

# ------------------------------------------------------
# FINAL ORDER SUMMARY
# ------------------------------------------------------
orders = []

orders.append(order)

# ------------------------------------------------------
# FINAL ORDER SUMMARY
# ------------------------------------------------------
orders = []

orders.append(order)

# ------------------------------------------------------
# FINAL ORDER SUMMARY
# ------------------------------------------------------
print("\n======================================================")
print("                 ORDER CONFIRMATION")
print("======================================================")

print("\nCUSTOMER DETAILS")
print("----------------")
print("Customer ID    :", customer[0])
print("Customer Name  :", customer[1])
print("Email          :", customer[2])
print("Phone          :", customer[3])
print("City           :", customer[4])
print("Address        :", customer[5])

print("\nCART DETAILS")
print("------------")
print("Product 1      :", cart[0])
print("Product 2      :", cart[1])
print("Total Items    :", len(cart))

print("\nPAYMENT DETAILS")
print("---------------")
print("Payment Method :", payment[0])
print("Payment Status :", payment[1])

print("\nORDER DETAILS")
print("-------------")
print("Order ID       :", order[0])
print("Order Status   :", order[5])

print("\n======================================================")
print("             ORDER PLACED SUCCESSFULLY")
print("======================================================")