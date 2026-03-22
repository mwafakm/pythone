# إنشاء الـ Dictionary
skills = {
    "HTML": 90,
    "CSS": 80,
    "Python": 30
}

# طباعة كل مهارة مع المستوى
print(f'"HTML Progress Is {skills["HTML"]}%"')
print(f'"CSS Progress Is {skills["CSS"]}%"')
print(f'"Python Progress Is {skills["Python"]}%"')

# إضافة مهارة جديدة
skills["AI"] = 20
print(f'"AI Progress Is {skills["AI"]}%"')