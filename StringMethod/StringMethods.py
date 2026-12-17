s = "python programming"

#Case Conversions methods
upper = s.upper() #uppercase
lower = s.lower() #lower
capitalize = s.capitalize() #first character capital
title = s.title() #first letter for eachword is capital
swapcase = s.swapcase() #vice versa upper to lower and lower to upper

print(title)

#Searching methods
find = s.find("thon") #find the first position of substring else -1
index = s.index("pro") #return first position else error
count = s.count("r") #count the characters occurances
startwith = s.startswith("pro") #return boolean if start with same substring or not
endwith = s.endswith("ing") #ruturn boolean if end with same substring or not

print(endwith)

#replace
sm = "i love animal"
replace = sm.replace("animal", "car") #it replace first word to second word

print(replace)

ss = "python java sql"
sl = ss.split() #it slit use to spit and store in list
print(sl)

join = " ".join(sl) #it used to join the list and store
print(join)

len = len(join) #return length of string
print(len)

inOperator = "p" in join #return boolean true or false
print(inOperator)

notInOperator = "x" in join #return boolean true or false
print(notInOperator)