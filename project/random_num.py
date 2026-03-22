import random
#loop
PLAYING = True
while PLAYING:
  choice = input ('Roll the dice? (y/n) : ').lower()
  if choice == 'y':
    die1 =  random.randint(1,6)
    die2 =  random.randint(1,6)
    print(f"Die 1: {die1}, Die 2: {die2}")

  elif choice == 'n':
    print("Thank you for playing!")
    break

  print("Invalid choice, please enter 'y' or 'n'.")


  #ask : rll the dice

  #if user enters y
  #  genrate  tow rundom numbers
  #print them
  #if user enters n
  # print thank you massage
  # terminate 
  #else
  # print invalid choice