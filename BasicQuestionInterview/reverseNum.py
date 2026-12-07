num = 12345

x = num
rev = 0
while x>0 :
    rem = x%10
    rev = (rev*10) + rem
    x=int(x/10)
    # or x // 10 is return the rounded in int

print("reverse number : ",rev)
