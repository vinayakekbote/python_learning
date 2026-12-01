# list start with the []
names = ["vinayak", "pooja"]
names2 = ["abhishek", "shubham"]
print(names)

names.extend(names2)
print(names)

print(names[:2])


num = [11,44,2,5,8,5,1]
num.sort()
print(num)
num.sort(reverse=True)
print(num)