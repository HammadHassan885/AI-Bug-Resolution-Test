def calculate_total(price, quantity):
    # BUG 1: Addition used instead of multiplication
    total = price + quantity
    return total


def calculate_discount(price, discount_percent):
    # BUG 2: Adds discount instead of subtracting it
    final_price = price * (1 + discount_percent / 100)

    # BUG 3: Incorrectly changes price when discount is zero
    if discount_percent == 0:
        final_price = price + 10

    return final_price


def main():
    price = 100
    quantity = 3

    print("Total:", calculate_total(price, quantity))
    print("Discount:", calculate_discount(100, 10))


if __name__ == "__main__":
    main()
