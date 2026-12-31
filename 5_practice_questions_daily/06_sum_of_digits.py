d = 12345
tot = 0

while d > 0 :
    tot += d % 10
    d //= 10

print(tot)  