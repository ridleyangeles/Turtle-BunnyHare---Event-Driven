birth_year = input("Enter your birth year: ") #when we use input(), it returns a string
print(type(birth_year))  #this will show that the type of birth_year is str
age = 2025 - int(birth_year)  #int() is use to convert string to integer (pwede ding float, bool, etc.)
print(type(age))  #this will show that the type of age is int
print(age)

""" ACTIVITY """

weight = input("Enter your weight in pounds: ")
weight_kg = int(weight) * 0.45  # Convert pounds to kilograms
print(weight_kg) 