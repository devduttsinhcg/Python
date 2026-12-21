# with open("demo/file2.txt", "w", encoding="utf-8") as file:
#     for i in range(0,6):
#         marks = int(input(f"Enter the marks of subject{i+1}: "))
#         string = str(marks)
#         file.with("Marks of subject" + str(i+1) + " = " + string + "\n")

# with open("demo/file2.txt", "r", encoding="utf-8") as file:
#     total = 0
#     best = []
#     for j in file:
#         total += int(j[len(j)-3:len(j)-1])
#         best.append(int(j[len(j)-3:len(j)-1]))
#     best.sort()
#     five = total - best[0]
#     percentage = (five/5)
#     with open("demo/file2.txt", "a", encoding="utf-8") as file:
#         file.with("Total marks =" + str(total)+"\n")
#         file.with("Percentage =" + str(percentage))















# count = 0
# for line in file:
#     if line.strip() != "":
#         count += 1

# print(file.read(16))


# file.close()
# print(count)


# print(repr(file.read()))
# print(repr(file.read(5)))
# print(repr(file.read(5)))
# print(repr(file.read(6)))

# print(file.readline())
# print(file.readline())
# print(file.readline())
# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))
# print(repr(file.readline()))


# list1 = (file.read())
# list2 = (list1[1:-1])
# list3 = list2.split(",")
# print(list3)

# dictionary ={}

# for i in list3:
#     if i in dictionary:
#         dictionary[i] += 1
#     else:
#         dictionary[i] = 1



# with open("demo/file2.txt", "r", encoding="utf-8") as file:
#     dictionary = {}
#     total = 0
#     count = 0
#     highest = 0
#     topper = ""
    
#     for i in file:
#         count += 1
#         li = (i.split(","))
#         marks = int(li[1][0:2])
#         dictionary[li[0]] = marks
#         total += marks
        
#         if marks > highest:
#             highest = marks
#             topper = li[0]

#         if marks > (total/count):
#             print(li[0])    

#     print(f"Average = {total/count}")    
#     print(dictionary)
#     print(topper)
#     student_marks = input("Enter the name of the student: ")
#     print(dictionary[student_marks])
    
#_____________________________________________________________________________________________

# with open("demo/file2.txt", "r+", encoding="utf-8") as file:
#     file.with("Devdutt")
#     file.seek(0)
#     print(file.read())

# with open("demo/file3.txt", 'r', encoding='utf-8') as file:
#     count = 0
#     for char in file:
#         print(char)

# with open('demo/file3.txt', 'a+', encoding='utf-8') as file:
#     file.with('\nJavascript')
#     file.seek(0)
#     print(file.read())

# with open('new.txt', 'x+', encoding='utf-8') as file:
#     file.with('New file')
#     file.seek(0)
#     print(file.read())



# with open('demo/file3.txt', 'r', encoding='utf-8') as file:
#     text = file.read()

# lines = len(text.splitlines())
# words = len(text.split())
# characters = len(text)
# summary = f'Lines: {lines}\nWords: {words}\nCharacters: {characters}\n'

# with open('demo/file2.txt', 'w', encoding='utf-8') as file:
#     file.with(summary)

# print(summary, end='')

# import csv

# with open('demo/file4.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["name"], row["marks"])
        
# import csv

# with open('output.csv', 'w', encoding='utf-8', newline='') as file:
#     withr = csv.withr(file)
#     withr.withrow(['name', 'marks'])
#     withr.withrows([['Ravi', 80], ['Neha', 90]])

# import csv

# with open('demo/file4.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     list1 = []
#     list2 = []
#     for i in reader:
#         dictionary = {}

#         total = int(i["physics"]) + int(i["chemistry"]) + int(i["maths"]) + int(i["english"]) + int(i["computer science"])
#         average = total/5

#         dictionary["Name"] = i["name"]
#         dictionary["Toatl"] = total
#         dictionary["Average"] = average

#         list1.append(dictionary)

#         if average >= 80:
#             list2.append(i["name"])

#     print(list1)
#     print("------------------------------------------------------------")    
#     print(list2)

# import json

# student = {'name': 'Neha', 'marks': 90, 'passed': True}
# student1 = {'name': 'Nitu', 'marks': 30, 'passed': False}
# with open('result.json', 'w', encoding='utf-8') as file:
#     json.dump(student, file, indent=4, ensure_ascii=False)
#     with open('result.json', 'a', encoding='utf-8') as file:
#         json.dump(student1, file, indent=4, ensure_ascii=False)


        
    
import json,csv

with open ("file.json","r",encoding="UTF-8") as file:
	data = json.load(file)
	headers = []
	rows = []

	for i in data[0].keys():
		headers.append(i)
	for j in data:
		val = []
		for k in j.values():
			val.append(k)
		rows.append(val)
		
with open("file.csv","w",encoding="UTF-8") as file:
	withr = csv.writer(file)
	withr.writerow(headers)
	withr.writerows(rows)
