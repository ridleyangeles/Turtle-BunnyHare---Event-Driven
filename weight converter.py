weight = int(input("Weight: "))
unit = input("(L)bs or (K)g: ")

if unit.upper() == "L":
    final_weight = weight * 0.45
    print(f"Weight in kilograms: {final_weight} kg")
else:
    final_weight = weight / 0.45
    print(f"Weight in pounds: {final_weight} lbs")  