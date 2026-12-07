text = "python"

rev1 = text[::-1]
print("method 1 : ",rev1)

rev2 = ""
for char in text:
    rev2 = char + rev2

print("method 2 : ",rev2)

