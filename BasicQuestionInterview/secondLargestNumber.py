numbers = [10, 50, 30, 80, 60]

large = numbers[0]
slarge = numbers[0]

for i in numbers:
    if i > large :
        slarge = large
        large = i
    elif i > slarge and i!=large :
        slarge = i

print("second largest number : ",slarge)