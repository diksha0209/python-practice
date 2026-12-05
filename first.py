# name="Diksha"
# roll_no="23EARCS047"
# age=22
# fav_color="Blue"
# print(name)
# print(roll_no)
# print(age)
# print(fav_color)
# print("My name is", name, "and my roll number is", roll_no, "I am", age, "years old and my favorite color is", fav_color)
student = {
    "name": "Diksha",
    "age": 21,
    "course": "B.Tech",
    "college": "Arya College"
}

print(student)
print(type(student))
student = {"name": "Diksha", "age": 21}

print(student["name"])
#del student["age"]
print(student)
print(type(student))
print(student.get("name"))
print(student.get("age", "Age not found"))
print("method student.keys():",student.keys())
print("method student.values():",student.values())
print("method student.items():", student.items())
print((list(student.keys())))
print((list(student.values())))
# print(student.clear())
# print(student.pop("name"))
student =dict(name="Diksha", age=21, course="B.Tech", college="Arya College")

words = ["A futures contrast is a derivative but the futures exchange doesn't call them derivatives they call them futures"]

frequency = {}

for sentence in words:
    for word in sentence.split():
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

print(frequency)




