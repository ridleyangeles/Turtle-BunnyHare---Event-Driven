has_high_income = True
has_good_credit = False

if has_high_income and has_good_credit:
    print("Eligible for loan")

else:
    print("Not eligible for loan")

has_good_credit = True
has_criminal_record = False

if has_good_credit and not has_criminal_record:
    print("Eligible for loan")
else:
    print("Not eligible for loan")

#AND = both conditions must be true otherwise if one of them is false, the whole expression is false
#OR = at least one condition must be true for the whole expression to be true
#NOT = negates the condition, if it is true it becomes false and vice versa