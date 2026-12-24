# Task 1

sku = "BK-1965-EN"

book_type = sku[:2]
year = sku[3:7]
language = sku[8:]

print(book_type)
print(year)
print(language)

# Task 2

raw_email = "  Viktor.K@Mail.com "

email = raw_email.strip().lower()
at_find = email.find("@")
user_name = email[:at_find]
print(user_name)


# Task 3

raw_code = "  AB12-CD34 "

code = raw_code.strip().lower()
code = code.replace(" ", "")
code = code.replace("-", "")
middle =len(code)//2
part1 = code[:middle]
part2 = code[middle:]

print(part1)
print(part2)

