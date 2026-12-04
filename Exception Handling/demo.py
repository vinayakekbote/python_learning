try:
    a = int(input("Enter a number : "))
except Exception as e:
    print("Exception occure : ", e)
else:
    print(a)
finally:
    print("I am always excecuted ")