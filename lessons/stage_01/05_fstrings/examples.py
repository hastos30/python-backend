title = "Dune"
price = 19.9
quantity = 3

print("Book: " + title + ", total: " + str(price * quantity))

print(f"Book: {title}, total: {price * quantity}")

print("Book: {title}")

print(f"{title.lower()} has {len(title)} letters")

message = f"Price: {price}"
price = 25
print(message)

total = price * quantity
print(f"Total: {total:.2f}")

total = 19.9 * 3
print(f"Total: {total:.2f}")
print(f"{450:.2f}")
print(f"{99.999:.2f}")

total_text = f"{total:.2f}"
print(total)
print(type(total_text))
print(total_text * 2)
