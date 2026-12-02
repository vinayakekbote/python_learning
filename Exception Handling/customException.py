class InsufficientBalanceError(Exception):
    pass

try:
    a = int(input("Enter the number : "))
    if a < 0 :
        raise ValueError("Number not be negative")

    if a < 100:
        raise InsufficientBalanceError("Balance should be more than 100")

except ValueError as e:
    print("Value error : ", e)

except InsufficientBalanceError as e:
    print("InsufficientBalanceError : ", e)

except Exception as e:
    print("Error", e)

else:
    print(a);