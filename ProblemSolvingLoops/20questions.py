#___________________________________________________________________________________________________________________    

# integer = input("Enter the number: ")
# target = "420"
# l = len(integer)
# flag = False

# for i in range(0, l):
#     if i < (l-2):
#         if integer[i] + integer[i+1] + integer[i+2] == target:
#             flag = True     
#             break
# if flag == True:
#     print("Caught")
# else:
#     print("Escaped")            

#___________________________________________________________________________________________________________________    

# def palindrome(string):
#     ll = len(string)
#     if ll % 2 == 0:
#         i = 0
#         j = int((ll/2) - 1)
#         flag = True
#         while i < j and flag:
#             if string[i] == string[j]:
#                 i += 1
#                 j -= 1
#                 flag = True
#             else:
#                 flag = False
#                 break        

#         k = int(ll/2)
#         m = ll-1
#         check = True
#         while k < m and flag:
#             if string[k] == string[m]:
#                 k += 1
#                 m -= 1
#                 flag = True
#             else:
#                 flag = False
#                 break
#         if flag == True and check == True:
#             return print("Yes")
#         else:
#             return print("No")
#     else:
#         ("Enter even string")     

# palindrome("namannaman")

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# c = input("Enter the target: ")
# count = 0

# for i in string:
#     if i == c:
#         count += 1
# print(f"Count of {i} = {count}")    

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# l = len(string)
# reverse = "" 

# for i in range(l-1,-1,-1):
#     reverse += string[i]
# print(reverse)    

#___________________________________________________________________________________________________________________    

# string = input("Enter the word: ")
# i = 0
# j = len(string) - 1
# flag = True

# while i < j:
#     if string[i] == string[j]:
#         i += 1
#         j -= 1
#         flag = True
#     else:
#         flag = False 

# if flag == True:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")    

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# count = 0

# for i in string:
#     if i in "aeiou":
#         count += 1
# print(count)

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# count = 0

# for i in string:
#     if chr(48)<= i <= chr(57):
#         count += 1
# print(count)

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# target = input("Ente the letter: ")
# l = len(string)

# for i in range(0, l):
#     if string[i] == target:
#         print(i)
#         break
#     else:
#         print(-1)
#         break

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# target = input("Enter the character: ")
# new = ""

# for i in string:
#     if i != target:
#         new += i
# print(new)

#___________________________________________________________________________________________________________________    

# string = input("Enter the string: ")
# target = input("Enter the subsring: ")
# s  = len(target)
# count = 0

# for i in range(0, len(string)):
#     if i <= len(string)-1:
#         if string[i:i+s] == target:
#             count += 1
# print(count)

#___________________________________________________________________________________________________________________    



