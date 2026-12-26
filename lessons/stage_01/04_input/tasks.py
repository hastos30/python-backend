# Task 1

total_pages = int(input("Pages in book: "))
read_per_day = int(input("Read pages per day: "))

print("Result:", total_pages // read_per_day, total_pages % read_per_day)

# Task 2

price = float(input("Enter price book: ").replace(",", "."))
quantity = int(input("Enter quantity books: "))

print(f"Price: {price} quantity: {quantity} result: {price * quantity}")

# Task 3

order_number = input("Enter last order number: ")

number = int(order_number[4:]) + 1

next_order_number = order_number[:4] + str(number)

print("Next orider number: ", next_order_number)

