numbers = [10, 45, 20, 89, 34]

large = max(numbers)
small = min(numbers)
print(" method 1 largest number : ",large)
print("smallest number : ",small)

l = 0
for i in numbers:
    if i>l :
        l = i

print("method 2 large : ", l)