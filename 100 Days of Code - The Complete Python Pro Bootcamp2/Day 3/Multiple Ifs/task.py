print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Child tickets are $5.")
    elif age <= 18:
        bill = 7
        print("Youth tickets are $7.")
    else:
        bill = 12
        print("Adult tickets are $12.")
    wants_picture = str(input("Would you like a picture taken? "))
    # photo_cost = 3
    if wants_picture == "Yes" or wants_picture == "yes":
        # print(f"Your total today will be: ${bill + photo_cost}")
        bill += 3
    # else:
    #     print(f"Your total today will be: ${bill}")
    print(f"Your total bill today is ${bill}")

else:
    print("Sorry you have to grow taller before you can ride.")
