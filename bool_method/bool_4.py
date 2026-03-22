num_one = 10
num_two = 20

# جمع المتغيرين
result = num_one + num_two
print(result)  # 30

# رفع الرقم للـ Exponent 3
exp_result = result ** 3
print(exp_result)  # 27000

# باقي القسمة على 26000
mod_result = exp_result % 26000
print(mod_result)  # 1000

# قسمة الرقم الناتج على 5 (تحويله تلقائيًا لـ float)
div_result = mod_result / 5
print(div_result)  # 200.0

# تحويل الرقم إلى String وطباعة نوعه
print(type(str(div_result)))  # <class 'str'>