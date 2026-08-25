#Request user to enter their name
username = str(input("Enter your name \n"))

#Request user to enter date of birth
year_of_birth = int(input("\nEnter your year of birth \n"))

#Calculate date of birth
current_year = 2026
user_age = current_year - year_of_birth

#Print feedback to user
print("\nHellow ", username, " you are ", user_age, " years old")



