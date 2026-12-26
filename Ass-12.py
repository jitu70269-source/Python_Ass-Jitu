import re

text = "My phone number is 01712345678"

pattern = r'\d{11}'

result = re.search(pattern, text)

if result:
    print("Phone number found:", result.group())
else:
    print("Phone number not found.")
