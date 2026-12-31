n= 12345
tot = 0

while n > 0 :
    tot += n % 10
    n //= 10

print(tot)