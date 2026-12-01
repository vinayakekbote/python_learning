marks = input("Enter marks : ")

if (int(marks) > 75) :
    print("O Grade")
elif(int(marks) > 60) :
    print("A Grade")
elif(int(marks) > 50) :
    print("B Grade")
elif(int(marks) >= 35) :
    print("C Grade")
else :
    print("Fails")