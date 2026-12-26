# Task 1

title = "Dune"
price = 12.5
quantity = 3

total_price = price * quantity

print(f"Title: {title}, "
    f"price: {price:.2f}, "
    f"quantity: {quantity}, "
    f"total: {total_price:.2f}")

# Task 2

price = 4.5
quantity = 3

price_text = f"{price:.2f}"
# price_text is a string, so * repeats it instead of multiplying
total = price * quantity

print(f"Price: {price_text}")
# добавил формат вывода float .2f
print(f"Total: {total:.2f}")

# Task 3

CENTS_IN_DOLLAR = 100

price_in_cents = 1235
quantity = 3

total_dollars = (price_in_cents * quantity) / CENTS_IN_DOLLAR

print(f"Total: {total_dollars:.2f}")
