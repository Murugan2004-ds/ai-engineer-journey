student = {"name": "Murugan","age":22,"skill":"python"}
print(student["name"])
print(student.get("city","not given"))

student["city"] = "Chennai"

for key, value in student.items():
    print(key, ":", value)