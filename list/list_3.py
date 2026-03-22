friends = ["Osama", "Ahmed", "Sayed", "Ali", "Mahmoud"]

# طباعة الأسماء رقم 2 و 3 و 4 (index 1 إلى 3)
print(', '.join(f'"{name}"' for name in friends[1:4]))

# طباعة آخر اسمين في القائمة
print(', '.join(f'"{name}"' for name in friends[-2:]))