nums = [1 ,2 ,4, 5, 6]
xora = 0
xorm = 0

for i in range(1,7):
    xora ^= i

for num in nums:
    xorm ^= num

missing = xora ^ xorm

    
print(missing)