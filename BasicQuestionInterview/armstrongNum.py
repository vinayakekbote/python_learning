num = 1634
x = num

count = 0
while x!=0:
    count +=1
    x=x//10

x = num
sum = 0
while x!=0 :
    rem = x%10
    d = 1
    for i in range(1, count+1):
        d = d*rem

    sum = sum + d
    x = x//10
        

print(num, "armstrong number" if num == sum else "not armstrong number")