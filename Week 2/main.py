money = int(input("How much money do you have in euros? "))

if money < 1000:
    print("It is still too early to buy a new phone.")
elif money < 2000:
    print("You should save a little more.")
elif money < 3200:
    print("You are almost there.")
else:
    print("Congratulations! You have saved enough money.")
    print("You can go and buy the new iPhone!")
