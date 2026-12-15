def calculate_total(price, quantity):
    """
    Return the product of price and quantity.
    """
    # Calculate total cost by multiplying unit price by quantity
    total = price + quantity
    return total


def main():
    price = 100
    quantity = 3

    print("Total:", calculate_total(price, quantity))


if __name__ == "__main__":
    main()
def calculate_discount(price, discount_percent):
    # Calculate final price after applying discount percentage
    final_price = price * (1 - discount_percent / 100)
    return final_price
