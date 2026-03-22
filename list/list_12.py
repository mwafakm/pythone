nums = {1, 2, 3}
letters = {"A", "B", "C"}

# الطريقة الأولى: union()
print(nums.union(letters))

# الطريقة الثانية: | (operator)
print(nums | letters)

# الطريقة الثالثة: update() مع نسخة من nums
combined = nums.copy()
combined.update(letters)
print(combined)