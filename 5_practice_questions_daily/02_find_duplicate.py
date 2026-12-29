nums = [1,2,3,2,4,3,5]
nums.sort()

for i in range(len(nums)):
    for j in range(i + 1 , len(nums)):
        
        if nums[i] == nums[j]:
            print(nums[i])