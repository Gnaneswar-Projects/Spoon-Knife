def calculate_total(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity cannot be negative")
    return price + quantity

print("Total:", calculate_total(10,2))
