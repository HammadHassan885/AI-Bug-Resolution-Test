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
    """
    Calculate the final price after applying a discount percentage.

    Parameters:
        price (float): The original price.
        discount_percent (float): Discount percentage (0-100).

    Returns:
        float: The price after discount.
    """
    # Convert the discount percentage to a fractional value and apply it
    final_price = price - (price * discount_percent / 100)
    return final_price
