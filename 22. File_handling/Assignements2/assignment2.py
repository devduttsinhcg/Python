# #_______________________________________________________________________________________________________________________________

import csv, json

# #_______________________________________________________________________________________________________________________________

# with open('students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["name"],":",row["marks"])

# #_______________________________________________________________________________________________________________________________

# with open('products.csv', 'w', encoding='utf-8', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(["name","price"])
#     writer.writerows([["Pen", 10], ["Notebook", 50], ["Pencil", 5]])

# #_______________________________________________________________________________________________________________________________

# with open('employees.csv', 'a', encoding='utf-8', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow([103, "Amit"])

# #_______________________________________________________________________________________________________________________________

# with open('student.json', 'r', encoding='utf-8', newline='') as file:
#     data = json.load(file)
#     for i in data:
#         print(i,":",data[i])
# #_______________________________________________________________________________________________________________________________

# profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}

# with open('profile.json', 'w', encoding='utf-8', newline='') as file:
#     json.dump(profile, file, indent=4, ensure_ascii=False)

# #_______________________________________________________________________________________________________________________________

# with open('marks.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     total = 0
#     count = 0
#     for row in reader:
#         count += 1 
#         total += int(row['marks'])

#     print("Toatal :",total)
#     print(f"Average : {(total/count):.2f}")

# #_______________________________________________________________________________________________________________________________

# with open('students1.csv', 'r', encoding='utf-8', newline='') as file:
#     rows = list(csv.reader(file))  

# #_______________________________________________________________________________________________________________________________

# with open('students1.csv', 'w', encoding='utf-8', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(rows[0])      
    
#     for row in rows[1:]:         
#         if int(row[1]) >= 40:
#             writer.writerow(row)

# #_______________________________________________________________________________________________________________________________

# user_input = input("Enter the key: ").capitalize().strip()

# with open('products1.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = list(csv.reader(file))

 #_______________________________________________________________________________________________________________________________

with open('results.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    headers = ["name","total","average","result"]
    rows = []

    for i in data:
        total = 0
        val = []
        count = 0
        for k in i.values():
            val.append(k) 
        for l in val[1].values():
            if l >= 40:
                count += 1
            total += l
        average = total/len(val[1].values())
        if count < len(val[1].values()):
            rows.append([val[0],total,average,"Fail"])
        else:
            rows.append([val[0],total,average,"Pass"])  
   
with open('report.csv', 'w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(rows)

#_______________________________________________________________________________________________________________________________
        
with open('products.json', 'r', encoding='utf-8') as file:
    data  = json.load(file)
    # for i in data.values():
    #     i.pop("price")
    print(data)
    with open('sales.csv', 'r', encoding='utf-8', newline='') as file:
        reader  = csv.DictReader(file)
        quantities = {}
        revenue = {}
        for j in reader:
            val = []
            for k in j.values():
                val.append(k)

            if val[0] in quantities:
                quantities[val[0]] += int(val[1])
            else:
                quantities[val[0]] = int(val[1])
            

