name = "Vinayak"

print(name[::-1])

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())

text = "python programming"
print(text.startswith("pytho"))
print(text.find("prog"))
print(text.count("p"))
print(text.endswith("ing"))

txt = "I Love Java"
new_txt = txt.replace("Java", "Python")
print(new_txt)

result = new_txt.split()
print(result)

languages = ["Java", "Python", "SQL"]
results = "-".join(languages)
print(results)