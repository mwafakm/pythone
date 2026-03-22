# True Values
print(bool(1))          # int غير صفرية → True
print(bool("Hello"))    # string غير فارغة → True
print(bool([1, 2, 3]))  # list غير فارغة → True
print(bool({ "a": 1 })) # dict غير فارغة → True

# False Values
print(bool(0))        # int صفرية → False
print(bool(""))       # string فارغة → False
print(bool([]))       # list فارغة → False
print(bool({}))       # dict فارغة → False