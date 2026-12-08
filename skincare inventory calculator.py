#project to understand variables,expression,input,conditionals,functions,loops & debugging (build a skincare inventory & expiry tracker)
#calculate the quantity & price,and that will be multiplying the number of product with it price 
total_inventory_value=0
def calculate_product_value (price,quantity):
    value= price * quantity 
    return value
while True:
    print("skincare inventory calculator:")
    product_name = input("enter product name:")
    price = float(input("enter product price:"))
    quantity = int(input("enter quantity in stock:"))
    expiry_days = int(input("day until expiry"))
    minimum_stock = int(input("minimum stock avaliabe"))

    product_value = calculate_product_value(price,quantity)
    total_inventory_value = total_inventory_value + product_value
    print("product"+ product_name)
    print(" product inventory value:",product_value) 
    
    if expiry_days <=30:
       print("warning: this product will be expirying soon")
    else: 
       print ("this product is not approching expiry")
    if quantity <= minimum_stock:
       print("warning: your stock is running low.")
    else:
       print("your stock level is sufficient.")
    
    add_another = input("do you want to add another product? yes/no:")
    if add_another != "yes":
       break 
print ("total inventory value:", total_inventory_value)
print ("thank you for using the program")
 