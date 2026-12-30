num = [10 , 25 , 5 , 40 , 30 ]
largest = float('-inf')
second_largest = float('-inf')

for i in num:
    
    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i != largest:
        second_largest = i 

# print(largest) 
# print("Largest:", largest)
print("Second Largest:", second_largest)


