names = ['John', 'Bob', 'Mosh', 'Sarah', 'Mary']
print(names)
print(names[2]) #can access by index
print(names[-1]) #can access by negative index(last element)
print(names[1:3]) #can access by slicing, left index indicates starting point, while right index is exclusive
print(names[1:]) #can access by slicing, left index indicates starting point, while right index is null which is can access until the end point of the list

names[0] = 'Jon' #can change the value of the list by index
print(names[0])

""" ACTIVITY """

numbers = [3, 10, 6, 2, 8, 4]
max_number = max(numbers) #find the maximum number in the list
for number in numbers: #loop through the list
    if number == max_number: #if the number is equal to the maximum number
        print(f'Maximum number is {number}') #print the maximum number
        break #break the loop after finding the maximum number 