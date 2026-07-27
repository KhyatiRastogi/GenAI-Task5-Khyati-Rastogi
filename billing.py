def calculate_total(prices):
    total_price = 0
    for price in prices:
        total_price += price

    return total_price

def apply_tax(amount):
    return amount*1.05

