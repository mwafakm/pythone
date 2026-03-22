




tries = 4
mainPassword = "python"

inputPassword = input("Enter your password: ")

while inputPassword != mainPassword:
  tries -= 1
  if tries == 0:
    print("No chances left!")
    break
  print("Wrong password! You have " + str(tries) + " chance left.")
  inputPassword = input("Enter your password: ")

if inputPassword == mainPassword:
  print("Welcome to the system!")


