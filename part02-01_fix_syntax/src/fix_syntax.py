number = int(input("Please type in a number: "))
if number > 100:
    print("The number was greater than one hundred")
    number = number - 100
    print("Now its value has decreased by one hundred")
    print(f"Its value is now {number}") # Верни это внутрь IF (с отступом)

# Только эти две строки должны быть без отступа (у левого края)
print(f"{number} must be my lucky number!")
print("Have a nice day!")