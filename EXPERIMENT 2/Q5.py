student = {
    "name": "rudra swain",
    "age" : 20,
    "course": "B_tech",
    "city": "buguda"
}

print ("dictonary data:")
print(student)

print("\nkeys in dictonary")
print(student.keys())

print("\nvalues in dictonary")
print(student.values())

print("\nkey-value pairs")
for key,value in student.items():
    print (key, ":",value)