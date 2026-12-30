import shop_utils

customer_name = input("enter your name: ")
item_name = input("item name: ")
price = float(input("unit price: "))
quantity = int(input("quantity: "))

total = shop_utils.calculate_total(price, quantity)
discount = shop_utils.calculate_discount(total)
amount_after_discount = total - discount
tax = shop_utils.calculate_tax(amount_after_discount)
final_price = shop_utils.calculate_final_price(total, discount, tax)
print("customer:", customer_name)
print("item:", item_name)
print("total:", total)
print("discount:", discount)
print("tax:", tax)
print("final price:",final_price )


