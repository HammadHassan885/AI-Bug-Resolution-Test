def calculate_total(price, quantity):
    """
    Return the sum of price and quantity.
    """
    total = price + quantity
    return total


def main():
    price = 100
    quantity = 3

    print("Total:", calculate_total(price, quantity))


if __name__ == "__main__":
    main()
def calculate_discount(price, discount_percent):
    # Bug: subtracting percentage directly instead of calculating percentage
    final_price = price - discount_percent
    return final_price
