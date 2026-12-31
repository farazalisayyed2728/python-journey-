s1 = "listen"
s2 = "listen"

f = {}
f2 = {}

for i in s1:
    f[i] = f.get(i , 0) + 1

for j in s2:
    f2[j] = f2.get(j , 0) + 1

if f == f2:
    print("True")
else:
    print("False") 


print(f)
print(f2)