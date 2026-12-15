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
