titel = "Dune"
price = 19.9
quantity = 3

print("Book: " + titel + ", total: " + str(price * quantity))

print(f"Book: {titel}, total: {price * quantity}")

print("Book: {title}")

print(f"{titel.lower()} has {len(titel)} letters")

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
