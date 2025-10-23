temp = 35

if temp != 30:
    print("It's a hot day.")
else:
    print("It's not a hot day.")

""" ACTIVITY """

full_name = input("Enter your full name: ")
verified_name = full_name
length_of_name = len(verified_name)

if length_of_name < 3:
    print(length_of_name)
    print("Name must be at least 3 characters.")
elif length_of_name > 50:
    print(length_of_name)
    print("Name must be a maximum of 50 characters.")
else:
    print(length_of_name)
    print("Name looks good.")