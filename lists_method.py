numbers = [5, 2, 1, 7, 4, 5, 5]
numbers.append(20) # Adding an element to the end of the list
print(numbers) 
numbers.insert(0,10) # Inserting an element at the beginning of the list and replace it at index 0
print(numbers)  
numbers.remove(2) # Removing the first occurrence of the element 2
print(numbers)
numbers.pop() # Removing the last element of the list
print(numbers) 
print(numbers.index(1)) # Finding the index of the first occurrence of the element 1
print(50 in numbers) # Checking if 50 is in the list
print(numbers.count(5)) # Counting the occurrences of the element 5
print(numbers.sort()) # Sorting the list in ascending order (it's none because the list is sorted in place)
numbers.sort() # Sorting the list in ascending order
print(numbers) 
numbers.reverse() # Reversing the list
print(numbers)
numbers.clear() # Clearing the list
print(numbers)

""" ACTIVITY """
numbers = [2, 2, 4, 6, 3, 4, 6, 1]

unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)
