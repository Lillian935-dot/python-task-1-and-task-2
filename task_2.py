#requesting user to enter their name
first_name = input("May i know your name? \n")

#greeting the user using their name
print("\nHello how are you doing ", first_name)

#asking how they are feeling
feeling = input("\nHow are you feeling?\n")

# using if statement to respond to the feeling
if feeling == "good":
    print("\nit is good to hear that you are good ", first_name)
else:
    print("do not worry", first_name)