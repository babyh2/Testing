def calculate_ticket_price(cinema, quantity):

    # check cinema
    valid_cinemas = {"Beta", "Lotte", "CGV"}
    if cinema not in valid_cinemas:
        return "Invalid"

    # check quanlity
    if quantity <= 0 or quantity > 100:
        return "Invalid"

    base_prices = {"Beta": 50, "Lotte": 100, "CGV": 200}
    base_price = base_prices[cinema]

    if quantity <= 9:
        discount = 0
    elif quantity <= 19:
        discount = 0.05
    elif quantity <= 49:
        discount = 0.10
    else:
        if cinema == "Beta":
            discount = 0.20
        else:
            discount = 0.15

    total_price = base_price * quantity * (1 - discount)
    return total_price