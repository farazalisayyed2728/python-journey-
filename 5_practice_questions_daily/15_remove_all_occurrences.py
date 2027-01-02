nums = [10 , 20 , 30 ,20, 40, 20 , 50]
target = 20

for i in range(len(nums)-1, -1 ,-1):
    if nums[i] == target :
        del nums[i]

print(nums)
        