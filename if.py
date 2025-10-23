is_hot = False
is_cold = True

if is_hot:
    print("It's a hot day")
    print("Drink plenty of water")
elif is_cold:
    print("It's a cold day")
    print("Wear warm clothes")
else:
    print("It's a lovely day")
    print("Enjoy your day")

""" ACTIVITY """

good_credit = True
house = 1000000

if good_credit:
    down_payment = house * 0.1
    print(f"Down payment: ${down_payment}")
else:
    down_payment = house * 0.2
    print(f"Down payment: ${down_payment}")
