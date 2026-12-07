text = "Hello Python Developer"

vowelCount = 0
for i in text:
    if i.lower() in "aeiou" :
        vowelCount +=1

print("vowels count : ", vowelCount)
