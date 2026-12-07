num = 123

x = num
rev = 0
while x!=0 :
    rem = x%10
    rev = (rev * 10) + rem
    x = x//10

if num == rev :
    print("palindrome number")
else :
    print("not palindrome number")