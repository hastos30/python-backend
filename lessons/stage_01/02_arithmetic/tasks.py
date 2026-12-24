# Task 1

book_price = 350
quantity = 3
delivery = 90
friends = 4

price_for_one_friend = ((book_price * quantity) + delivery) / friends

print("Price for one friend:", price_for_one_friend)

# Task 2

price_in_cents = 1999
quantity = 3

total_in_cents = price_in_cents * quantity

print(total_in_cents // 100, total_in_cents % 100)

# Task 3

books = 19
page_size = 10

pages = (books + page_size - 1) // page_size
print(pages)
