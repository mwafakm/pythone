

age = int(input ("What\' s your age ?") .strip())

#get gae in all time units
months = age * 12
weeks = months * 4
days = age * 365
hours = days *24
minutes = hours * 60
second = minutes * 60

print ('you lived for:')
print(f"{months} months")
print(f"{weeks:,} weeks")
print(f"{hours:,} hours")
print(f"{minutes:,} minutes")
print(f"{minutes:,} minutes")