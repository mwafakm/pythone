email = input().strip().lower()

# تقسيم البريد إلى جزئين حول @
name_part, domain_part = email.split("@")

# تقسيم الـ domain حول النقطة
provider, tld = domain_part.split(".")

print(f"Your Name Is {name_part.capitalize()}")
print(f"Email Service Provider Is {provider}")
print(f"Top Level Domain Is {tld}")