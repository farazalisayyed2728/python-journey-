nums = [10, 25, 5, 40, 15]
largest = 0
# Expected Output: 40

for i in nums:
      if i > largest:
            largest = i


print("largest :", largest)

# for i in range(len(nums)):
#     for j in range(i + 1,len(nums)):
#             if nums[i] > nums[j]:
#                   nums[j] == nums[i]
#                   j += 1

#                   print([i ,j])
