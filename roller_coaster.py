height_inches = int(input("Enter your height in inches "))
age = int(input("Enter your age "))
if height_inches >= 48 and age >= 12:
    print("You can ride!")
elif height_inches > 0 and age > 0:
    print("You don't meet the height or age requirement.")
else:
    print("Enter a proper value.")