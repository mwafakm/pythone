friends = ("Osama", "Ahmed", "Sayed")

# تحويل إلى قائمة لتغيير العنصر
temp_list = list(friends)
temp_list[0] = "Elzero"

# إعادة إلى Tuple
friends = tuple(temp_list)

# طباعة النتائج
print(friends)
print(type(friends))
print(f"{len(friends)} Elements")