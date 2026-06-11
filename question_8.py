import json

s_list = [
    {"name": "Amit","age": 20,"city":"Bhopal","marks": 85},
    {"name": "Akansha","age":19,"city":"Indore","marks":72},
    {"name": "Harsh","age":21,"city":"Gwalior","marks": 88}
]


f = open("students.json", "w")
json.dump(s_list, f)
f.close()

try:
    f = open("students.json", "r")
    data = json.load(f)
    print("Students with marks > 75:")
    
    for i in data:
        if i["marks"] > 75:
            print(i["name"])
    f.close()

except FileNotFoundError:
    print("File not foundY  wklar")