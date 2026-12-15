person = dict(name="Arun", age=19)
# person.update([{"course": "Python"} {"Marks": 89}])
print(person)

person.update({"course":["Python", {"marks": 95}] })
print(person)
print(person["course"][1]["marks"])

second_person = {1:"hello", True:"World", False:True , 0:"World", "":"klfekjf"}
print(second_person)

student = {"name":"Dev", "Age":18}
for key in student:
    print(key, sep="evef", end=" ")

print()

print(student.get("name", "lk"))

#_______________________________________________________________________________________________________________________________

# counta = 0
# counto = 0
# dictionary = {"apple": 0, "orange": 0}
# newdictionary = {}

# while True:
#     fruits = input("Enter the name of the fruit: ").lower()
    
#     if fruits == "apple":
#         counta += 1
#     elif fruits == "orange":
#         counto += 1
#     else:
#         print("Fruit not recognized. Please enter apple or orange.")
#         continue

#     for i in dictionary:
#         if i == "apple":
#             newdictionary[i] = counta
#         elif i == "orange":
#             newdictionary[i] = counto

#     print(newdictionary)

#_______________________________________________________________________________________________________________________________

# dictionary = {"apple": 0, "orange": 0}

# while True:
#     fruits = input("Enter the name of the fruit: ").lower()

#     for i in dictionary:

#         if fruits == "apple" and i == "apple":
#             dictionary[i] += 1

#         elif fruits == "orange" and i == "orange":
#             dictionary[i] += 1

#     print(dictionary)

#_______________________________________________________________________________________________________________________________
    
dictionary = {"apple": 0, "orange": 0}

while True:
    fruits = input("Enter the name of the fruit: ").lower()

    if fruits in dictionary:
        dictionary[fruits] += 1

    print(dictionary)
    print("______________________________________________________________________________________________________")
    print()

    