n = int(input("Enter the number: "))

for i in range(n):
    for j in range(n):
        if j % 2 == 0:
            print("0", end="")
        else:
            print("1", end="")
    print()            
#____________________________________________________________________________________________________________________________________________________________________

n = int(input("Enter the number: "))

for i in range(1,n+1):
    for j in range(1, 2*n + 1):
        if j % 2 == 0:
            print(j , end=" ")
        else:
            print("", end=" ")    
    print()    

#____________________________________________________________________________________________________________________________________________________________________

rows = 3
columns = 6
for i in range(rows):
    for j in range(1, columns + 1):
        if j % 2 == 0:
            print(j, end=" ")
    print()
#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N):
    for j in range(1, N + 1):
        if j % 2 != 0:
            print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

for i in range(1, 5):
    for j in range(1, 5):
        if (i + j) % 2 == 0:
            print("E", end=" ")
        else:
            print("O", end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, N + 1):
        if i == j:
            print("Same", end=" ")
        else:
            print("Different", end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N):
    for j in range(N):
        if i == j:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

for i in range(1, 6):
    for j in range(1, 6):
        if i % j == 0:
            print("X", end=" ")
        else:
            print("-", end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, N + 1):
        if j % i == 0:
            print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, N + 1):
        if i + j > N:
            print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, N + 1):
        product = i * j
        if product % 2 == 0:
            print(i, j, product)

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, N + 1):
        if i == j:
            print("SPECIAL", end=" ")
        elif i + j == N:
            print("PAIR", end=" ")
        else:
            print("NORMAL", end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in range(3):
        print(i, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in range(3):
        print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        if i == j:
            print(i, j, "Same")
        else:
            print(i, j, "Different")

#____________________________________________________________________________________________________________________________________________________________________

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
for i in s1:
    for j in s2:
        if i == j:
            print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
total = 0
for i in s1:
    for j in s2:
        if i == j:
            total += 1
print(total)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in range(len(s)):
    already_printed = False
    for j in range(i):
        if s[i] == s[j]:
            already_printed = True
    if not already_printed:
        frequency = 0
        for j in s:
            if s[i] == j:
                frequency += 1
        print(s[i], "=", frequency)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
vowels = "AEIOUaeiou"
for i in s:
    is_vowel = False
    for j in vowels:
        if i == j:
            is_vowel = True
    if is_vowel:
        print(i, "= Vowel")
    else:
        print(i, "= Consonant")

#____________________________________________________________________________________________________________________________________________________________________

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
for i in range(len(s1)):
    found = False
    for j in s2:
        if s1[i] == j:
            found = True
    already_printed = False
    for k in range(i):
        if s1[i] == s1[k]:
            already_printed = True
    if found and not already_printed:
        print(s1[i])

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in range(len(s)):
    for j in range(len(s)):
        if i != j:
            print(s[i], s[j])

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        if i == j:
            print(i, j, "Same")
        else:
            print(i, j, "Different")

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
vowels = "AEIOUaeiou"
for i in s:
    for j in s:
        first_vowel = False
        second_vowel = False
        for k in vowels:
            if i == k:
                first_vowel = True
            if j == k:
                second_vowel = True
        if first_vowel and not second_vowel:
            print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        if ord(i) >= 65 and ord(i) <= 90:
            first = "Upper"
        else:
            first = "Lower"
        if ord(j) >= 65 and ord(j) <= 90:
            second = "Upper"
        else:
            second = "Lower"
        if first == second:
            print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        difference = ord(i) - ord(j)
        if difference < 0:
            difference *= -1
        print(i, j, "->", difference)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        if ord(i) < ord(j):
            print(i, j, "Increasing")
        elif ord(i) > ord(j):
            print(i, j, "Decreasing")
        else:
            print(i, j, "Same")

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N, 0, -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, i + 1):
        print(i * j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, i + 1):
        if j % 2 == 0:
            print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N):
    for j in range(i):
        print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    print(i, "->", end=" ")
    for j in range(1, i + 1):
        if i % j == 0:
            print(j, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    total = 0
    for j in range(1, i):
        if i % j == 0:
            total += j
    if total == i:
        print("Perfect:", i)

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(2, N + 1):
    factors = 0
    for j in range(1, i + 1):
        if i % j == 0:
            factors += 1
    if factors == 2:
        print(i, end=" ")

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(2, N + 1):
    factors = 0
    for j in range(1, i + 1):
        if i % j == 0:
            factors += 1
    if factors == 2:
        print(i, "->", end=" ")
        for j in range(1, i + 1):
            if i % j == 0:
                print(j, end=",")
        print()

#____________________________________________________________________________________________________________________________________________________________________

A = int(input("Enter A: "))
B = int(input("Enter B: "))
for i in range(1, A + 1):
    for j in range(1, B + 1):
        if A % i == 0 and B % j == 0 and i == j:
            print(i, end=" ")

#____________________________________________________________________________________________________________________________________________________________________

A = int(input("Enter A: "))
B = int(input("Enter B: "))
limit = int(input("Enter limit: "))
for i in range(1, limit + 1):
    if i % A == 0 and i % B == 0:
        print(i, end=" ")

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
greatest = 0
x = 0
y = 0
for i in range(1, N + 1):
    for j in range(1, N + 1):
        product = i * j
        if product > greatest:
            greatest = product
            x = i
            y = j
print("Pair =", x, y)
print("Product =", greatest)


# Q56 Pair With Target Sum
N = int(input("Enter N: "))
target = int(input("Enter target: "))
for i in range(1, N + 1):
    for j in range(1, N + 1):
        if i + j == target:
            print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(i):
        print("*", end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(i):
        print(i, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N, 0, -1):
    for j in range(i):
        print("*", end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(N - i):
        print(" ", end="")
    for k in range(i):
        print("*", end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(N - i):
        print(" ", end="")
    for k in range(1, 2 * i):
        print(k, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(N - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print(i, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N, 0, -1):
    for j in range(N - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print(k + 1, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(N - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()
for i in range(N - 1, 0, -1):
    for j in range(N - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

rows = int(input("Enter rows: "))
columns = int(input("Enter columns: "))
for i in range(rows):
    for j in range(columns):
        if i == 0 or i == rows - 1 or j == 0 or j == columns - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == N:
            print("*", end="")
        else:
            print(" ", end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N):
    for j in range(N):
        if i == 0 or i == N - 1 or j == 0 or j == N - 1:
            print(1, end="")
        else:
            print(0, end="")
    print()

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(N):
    for j in range(N):
        if i == j or i + j == N - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

word = input("Enter a word: ")
N = int(input("Enter N: "))
for i in word:
    for j in range(1, N + 1):
        print(i + str(j), end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in s:
    for j in s:
        difference = ord(i) - ord(j)
        if difference < 0:
            difference *= -1
        if difference > 5:
            print(i, j)

#____________________________________________________________________________________________________________________________________________________________________

sentence = input("Enter a sentence: ")
words = sentence.split()
for i in words:
    for j in words:
        if i[0] == j[0]:
            result = "Same"
        else:
            result = "Different"
        print(i, j, len(i), len(j), result)

#____________________________________________________________________________________________________________________________________________________________________

for i in range(1, 4):
    total = 0
    print("Student", i)
    for j in range(1, 5):
        marks = int(input("Enter marks: "))
        total += marks
    average = total / 4
    print("Total =", total)
    print("Average =", average)

#____________________________________________________________________________________________________________________________________________________________________

N = int(input("Enter N: "))
for i in range(1, N + 1):
    print("Table of", i)
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()

#____________________________________________________________________________________________________________________________________________________________________

for i in range(1, 3):
    present = 0
    absent = 0
    for j in range(1, 5):
        status = input("Enter P/A: ")
        if status == "P":
            present += 1
        else:
            absent += 1
    print("Student", i)
    print("Present =", present)
    print("Absent =", absent)

#____________________________________________________________________________________________________________________________________________________________________

rows = int(input("Enter rows: "))
columns = int(input("Enter columns: "))
for i in range(rows):
    for j in range(1, columns + 1):
        character = chr(65 + i)
        print(character + str(j), end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

rows = int(input("Enter rows: "))
seats = int(input("Enter seats: "))
for i in range(rows):
    for j in range(1, seats + 1):
        if j % 2 != 0:
            print(100, end=" ")
        else:
            print(150, end=" ")
    print()

#____________________________________________________________________________________________________________________________________________________________________

highest = 0
highest_student = 0
for i in range(1, 3):
    present = 0
    absent = 0
    for j in range(1, 5):
        status = input("Enter P/A: ")
        if status == "P":
            present += 1
        else:
            absent += 1
    print("Student", i)
    print("Present =", present)
    print("Absent =", absent)
    if present > highest:
        highest = present
        highest_student = i
print("Highest attendance: Student", highest_student)

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
for i in range(len(s)):
    frequency = 0
    already_printed = False
    for j in range(i):
        if s[i] == s[j]:
            already_printed = True
    for j in s:
        if s[i] == j:
            frequency += 1
    if frequency > 1 and not already_printed:
        print(s[i])

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
found = False
for i in range(len(s)):
    for j in range(i):
        if s[i] == s[j] and not found:
            print(s[i])
            found = True
if not found:
    print("No repeated character")

#____________________________________________________________________________________________________________________________________________________________________

s = input("Enter a string: ")
result = ""
for i in s:
    found = False
    for j in result:
        if i == j:
            found = True
    if not found:
        result += i
print(result)

#____________________________________________________________________________________________________________________________________________________________________

s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
if len(s1) != len(s2):
    print("Not Anagram")
else:
    match = True
    for i in s1:
        count1 = 0
        count2 = 0
        for j in s1:
            if i == j:
                count1 += 1
        for j in s2:
            if i == j:
                count2 += 1
        if count1 != count2:
            match = False
    if match:
        print("Anagram")
    else:
        print("Not Anagram")

#____________________________________________________________________________________________________________________________________________________________________

s1 = input("Enter first sentence: ")
s2 = input("Enter second sentence: ")
words1 = s1.split()
words2 = s2.split()
for i in range(len(words1)):
    found = False
    for j in words2:
        if words1[i] == j:
            found = True
    already_printed = False
    for k in range(i):
        if words1[i] == words1[k]:
            already_printed = True
    if found and not already_printed:
        print(words1[i])

#____________________________________________________________________________________________________________________________________________________________________

sentence = input("Enter a sentence: ")
words = sentence.split()
for i in range(len(words)):
    frequency = 0
    already_printed = False
    for j in range(i):
        if words[i] == words[j]:
            already_printed = True
    for j in words:
        if words[i] == j:
            frequency += 1
    if frequency > 1 and not already_printed:
        print(words[i])

#____________________________________________________________________________________________________________________________________________________________________

sentence = input("Enter a sentence: ")
words = sentence.split()
for i in range(len(words)):
    frequency = 0
    for j in words:
        if words[i] == j:
            frequency += 1
    if frequency == 1:
        print(words[i])

#____________________________________________________________________________________________________________________________________________________________________

sentence = input("Enter words: ")
words = sentence.split()
for word in words:
    palindrome = True
    for i in range(len(word) // 2):
        if word[i] != word[len(word) - 1 - i]:
            palindrome = False
    if palindrome:
        print(word, "is a palindrome")

#____________________________________________________________________________________________________________________________________________________________________

sentence = input("Enter words: ")
words = sentence.split()
longest = ""
for word in words:
    palindrome = True
    for i in range(len(word) // 2):
        if word[i] != word[len(word) - 1 - i]:
            palindrome = False
    if palindrome:
        if len(word) > len(longest):
            longest = word
if longest != "":
    print("Longest palindrome =", longest)
else:
    print("No palindrome found")

#____________________________________________________________________________________________________________________________________________________________________

    




