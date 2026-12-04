from functools import reduce

#2. Use map() to multiply every number by 3.

xlist = [1,2,3,4,5]
ml = list(map(lambda x : x * 3, xlist))
print(ml)

odd = list(filter(lambda x : x%2!=0, xlist))
print(odd)

sum = reduce(lambda x,y : x + y, odd)
print(sum)
