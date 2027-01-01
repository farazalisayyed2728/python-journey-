nums = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

# Expected Output:
# {
#     1: 1,
#     2: 2,
#     3: 3,
#     4: 4
# }

f={}

for i in nums:
    f[i] = f.get(i , 0) + 1

print(f)