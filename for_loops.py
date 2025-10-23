for item in range(5, 10, 2): #range function is used to generate a sequence of numbers. the first placeholer indicates the start, next one is the end, and last is the incrementation
    print(item)

for item in "pyuthon": #in this case, the for loop iterates over each character in the string "python"
    print(item)

for item in ["ridley", "angeles", "bogart"]: #in this case, the for loop iterates over each element in the list
    print(item)

""" ACTIVITY """
prices = [10, 20, 30] #the square brackets called as list, which is a collection of items
total = 0
for price in prices:
    total += price  #+= called augmented operators
print(f'Total: {total}')