my_list = [1, 2, 3, 3, 4, 5, 1]

# استخراج القيم المميزة
unique_list = list(dict.fromkeys(my_list))  # يحافظ على الترتيب الأصلي

# طباعة النتائج
print(', '.join(str(i) for i in unique_list))
print(type(unique_list))
print(', '.join(str(i) for i in unique_list[:-1]))