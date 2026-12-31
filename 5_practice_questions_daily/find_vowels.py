string = "Hello World"
vow = "aeiou"

count = 0

for i in string.lower():
    if i in vow:
        count += 1

print(count)  # 3