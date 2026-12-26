import re

email = input("Enter your email address: ")
phone = input("Enter your phone number: ")

email_pattern = r'^[\w.-]+@[\w.-]+\.\w+$'
phone_pattern = r'^01[3-9]\d{8}$'

if re.match(email_pattern, email):
    print("Valid Email Address")
else:
    print("Invalid Email Address")

if re.match(phone_pattern, phone):
    print("Valid Phone Number")
else:
    print("Invalid Phone Number")
