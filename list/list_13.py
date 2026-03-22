my_set = {1, 2, 3}

# طباعة المحتوى الأصلي
print(my_set)

# إفراغ المحتوى
my_set.clear()
print(my_set)

# إضافة عنصرين
my_set.update(["A", "B"])
print(my_set)

# محاولة إزالة عنصر غير موجود بدون خطأ
my_set.discard("C")