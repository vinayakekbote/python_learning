import json

json_data = {
    "id" : 1,
    "name" : "Vinayak Shankar Ekbote",
    "course" : "cse",
    "city" : "solapur",
    "skills" : ["python", "java"]
}

#Convert the python object to the json
convert_json = json.dumps(json_data, indent=4)

print(convert_json)


#Convert json to the python object
convert_python_object = json.loads(convert_json)

print(convert_python_object)