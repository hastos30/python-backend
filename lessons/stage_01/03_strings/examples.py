title = "Dune Messiah"
print(title[0])
print(title[3])
print(len(title))

print(title[len(title)-1])
print(title[-1])

print(title[0:4])
print(title[:4])
print(title[5:])
print(title[-7:])

print(title[5:100])

raw_email = "    Viktor@Mail.com  "
raw_email.strip()
print(raw_email)

email = raw_email.strip().lower()
print(email)
print(len(raw_email), len(email))

author = "   Frank    Herbert  "
print(author.strip())

phone = "+7 900 123 45 67"
print(phone.replace(" ", ""))
print(phone.replace("-", ""))
