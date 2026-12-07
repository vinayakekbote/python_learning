text = "aabbcde"

for i in range(len(text)):
    b=True
    for j in range(len(text)):
        if i==j: continue
        elif text[i] == text[j] : 
            b=False
            break

    if b:
        print(text[i]," first non repeating char")
        break

