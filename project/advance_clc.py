

print("#" * 50)
print("You can convert your age in years to months, days or weaks." .center(80 , '#'))
print("#" * 50)
print("--------------------------------------------------")


age = input ("Please enter your age: ").strip()


unit = input ("Please enter the unit of your age (years/months/days ): ").strip().lower()

months = int(age) * 12
weaks = months * 4
days = int(age) * 365 

if unit == "months" or unit == "m":
    print("you chose the unit of months")
    print(f"you lived for {months:,} months.")
elif unit == "days" or unit == "d":
    print("you chose the unit of days")
    print(f"you lived for {days:,} days.")
elif unit == "weaks" or unit == "w":
    print("you chose the unit of weaks")
    print(f"you lived for {weaks:,} weaks.")