numbers = [10, 20, 30]

numbers.append(40)

print(numbers)

#____________________________________________________________________________________________________________________

fruits = ["apple", "mango"]
y  = fruits.insert(0, "banana" )
print(fruits)

#____________________________________________________________________________________________________________________

numbers = [10, 20, 30, 20, None]
x = [20,10]
numbers.remove(x.extend([5,6]))

print(numbers)

#____________________________________________________________________________________________________________________

numbers = [10, 20, 30, 40]

last_value = numbers.pop()
print(last_value) 
print(numbers)    

removed_value = numbers.pop(1)
print(removed_value)  
print(numbers)        

#____________________________________________________________________________________________________________________

# numbers = [10, 20, 30, 20]
# x = [20,20]
# y = []
# y.extend(x)

# numbers.remove()

# print(numbers)

#____________________________________________________________________________________________________________________

def change_position(list,n,m):
  y = list[n]
  del list[n]
  list.insert(m, y)
  return list

numbers = [1, 2, 2, 3, 4]
# change_position(numbers, 2,4)
while 2 in numbers:
    for num in numbers:
        if num == 2:
            numbers.remove(num)
else:
    print(numbers)

# for num in numbers:
#   if num == 2:
#     continue
#   else:
#     numbers.append(num)
# print(numbers)

#____________________________________________________________________________________________________________________

# boolean = [1,1,2,3]
# boolean.remove(1)
# print(boolean)
# boolean.remove(1)
# print(boolean)

#____________________________________________________________________________________________________________________

# numbers = [10, 20, 30, 40]
# x = 1
# y = numbers[x]
# del numbers[x]
# numbers.insert(2, y )
# print(numbers)

#____________________________________________________________________________________________________________________

a = []
a.append(a)
print(a)

#____________________________________________________________________________________________________________________

numbers = [10, 20, 30, 40, 20]
print(numbers.index(30))
print(numbers.count(20))

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

#____________________________________________________________________________________________________________________

numbers = [10, 20, 30, 40, 20]
numbers[1:4] = [200,300]
print(numbers)

#____________________________________________________________________________________________________________________

marks = [
    [80, 75, 90],
    [65, 85, 70],
    [95, 90, 88]
]

for i in range(len(marks)):
    total = 0
    for j in range(len(marks[i])):
        total += marks[i][j]
    print(f"Average marks of student {i+1} = ", total/3)

print()

for i in range(len(marks)):
    total = 0
    for j in range(len(marks[i])):
        total += marks[j][i]
    print(f"Average marks of student in subject {i+1} = ", total/3)

#____________________________________________________________________________________________________________________

spiral =[
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
]

for i in range(0,len(spiral[0])):
    if i % 2 == 0:
        for j in range(0,len(spiral)):
            print(spiral[j][i], end=" ")
        print()
    else:
        for j in range(len(spiral)-1, -1, -1):
            print(spiral[j][i], end=" ")
        print()
print()
print()
#____________________________________________________________________________________________________________________

hard = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
left = 0
top = 0
right = len(hard)-1
bottom = len(hard)-1

for i in range(right + 1):
    print(hard[left][i], end=" ")
print()
top+=1
for i in range(top, bottom+1):
    print(hard[i][bottom], end=" ")
print(hard[2][1])
for i in range(1):
    print(hard[2][i], end=" ")    
for i in range(0,2):
    print(hard[1][i], end=" ")

    
    

    
    
