print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
age = int(input("What is your age? "))

if height >= 120:
    print("You can ride the rollercoaster")
    if age == 18:
        print("Your ticket will be $12 please. ")
    elif age > 18:
        print("Your ticket will be $12 please. ")
    elif age >= 12 and age < 18:
        print("Your ticket will be $7 please. ")
    else:
        print("Your ticket will be $5 please. ")
else:
    print("Sorry you have to grow taller before you can ride.")
