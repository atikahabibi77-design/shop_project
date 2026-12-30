def calculate_total(price, quantity):
    return price * quantity 

def calculate_discount(total_amount):
    if total_amount < 500000:
        discount = 0
    elif total_amount >= 500000 and total_amount < 1000000:
        discount = total_amount * 0.05
    elif total_amount >= 1000000 and total_amount < 2000000:
        discount = total_amount * 0.10
    else:
        discount = total_amount * 0.15
    return discount

def calculate_tax(amount_after_discount):
    return amount_after_discount * 0.10

def calculate_final_price(total_amount, discount, tax):
    return total_amount - discount + tax