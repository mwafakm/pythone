

name = "Osama" 
print("s" in name) #True
print("a" in name) #True
print("A" in name)  #False

print("#" * 50)

friends = ["Ahmad", "Sayed" , "Mahmoud"]

print("Osama" in friends)  #False

print("Sayed" in friends)  #True

print("Mahmoud" not in friends)  #False


# using in and  not in with condition
Counteriesone = ["Egypt " , "KSA" , "Kuwait " , "Bahrain"]
CounteriesoneDiscount = 80

countriesTOw = ["Italy" , "USA"]
CounteriesTwoDiscount = 50

myCountry = "Egypt"

if myCountry in Counteriesone:
    print(f"helloyou havea discount equal to ${CounteriesoneDiscount}")

elif myCountry in countriesTOw:
    print(f"helloyou havea discount equal to ${CounteriesTwoDiscount}")
else:    print("sorry you dont have a discount")


