n = 11

b=True
for i in range(2, n):
    if n%i==0 :
        b=False
        break

print(n, "prime number" if b else "not prime number")
