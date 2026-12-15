def show(n):
    if n == 0:
        print("Stop")
        return

    print(n)
    show(n - 1)
    print(n)

show(2)

# Output ==> 2 1 stop 1 2

#____________________________________________________________________________________________________________________

def sum(n):
    if n == 0:
        return 0

    return n + sum(n - 1)

# Here base case is n == 0 because it tell the function to stop when n is equal to zero, the function is used to find the addition of numbers from 1 to n when n = 0 it stops.

#____________________________________________________________________________________________________________________

# def count(n):
#     if n == 0:
#         return

#     count(n + 1)

# Output ==> this is wrong code because count(2) will never reach count (0) which is its base case and will eventually become 3 than 4 upto infinity which causes recursion error.

def count(n):
    if n == 0:
        return

    count(n - 1)

#____________________________________________________________________________________________________________________

# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))

# It will give typeerror because when the function reaches it base case it returns 0 to the answer(0) function and now the function answer(1) will return none because thers is not return which will casue addition of 2 + None which is not possible.

#____________________________________________________________________________________________________________________

def countdown(n):
    if n == 0:
        print("Done")
        return
     
    print(n)
    countdown(n-1)

countdown(5)

#____________________________________________________________________________________________________________________

def count_up(n):
    if n == 0:
        return
    count_up(n - 1)
    print(n)

count_up(5)

#____________________________________________________________________________________________________________________

def sum(n):
    if n == 0:
        return 0

    return n + sum(n-1)

print(sum(5))

#____________________________________________________________________________________________________________________

def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n-1)

print(factorial(4))

#____________________________________________________________________________________________________________________

def sum_of_ks(n):
    if n < 10:
        return n

    sum = n % 10 + sum_of_ks(n // 10)

    if sum > 10:
        return sum_of_ks(sum)

    return sum

print(sum_of_ks(583))

#____________________________________________________________________________________________________________________

def power(n, m):
    if m == 0:
        return 1

    return n * power(n, m - 1)

print(power(2, 5)) 
print(power(9, 0))  
print(power(3, 1))  

#____________________________________________________________________________________________________________________

def count_digit(n):

    if n < 10:
        return 1

    return 1 + count_digit(n//10)
    
print(count_digit(5382))
print(count_digit(6))     
print(count_digit(0))      

#____________________________________________________________________________________________________________________

def reverse_text(name):
    k = len(name)
    rest = name[0:k-1]

    if k == 0:
        return ""

    return name[k-1] + reverse_text(rest)

print(reverse_text("Hellojiuwehgig"))   

#____________________________________________________________________________________________________________________

def fibonacci(n):
  if n == 0:
    return 0
  
  if n == 1:
    return 1
  
  return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(0)) 
print(fibonacci(1))  
print(fibonacci(6))  

#____________________________________________________________________________________________________________________

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)

# print(mystery(4))    

# Output ==> 3 and the value of mystery(1) is 1 and myster(0) is 0.

#____________________________________________________________________________________________________________________

def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(0))

#____________________________________________________________________________________________________________________

def stop_at_zero(n):
    if n == 0:
        return

    stop_at_zero(n-1)

#____________________________________________________________________________________________________________________

def fibonnaci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonnaci(n-1) + fibonnaci(n-2)

print(fibonnaci(3))

#____________________________________________________________________________________________________________________

count = 0

def lab3(n):
    global count
    count += 1
    name = n - count
    if count > 4:
        return
    print(count)
    lab3(name)

lab3(4)

#____________________________________________________________________________________________________________________

# QUESTION 1!

def even_positions(n):
    k = len(n) - 2

    if k < 0:
        return 0
    
    l = int(n[k])
    rest = n[0:k]

    return l + even_positions(rest)

print(even_positions("583246"))

#____________________________________________________________________________________________________________________

# QUESTION 2!

def reverse_number(n):
    if n == 0:
        return 0
    length = count_digit(n) - 1  
    last = n % 10
    rest = n // 10
    reverse = last * (10**length) + reverse_number(rest)
    return reverse

print(reverse_number(4827))

def reverse(n):
    last = n % 10
    rest = n //10
    if n == 0:
        return
    print(last, end="")
    reverse(rest)

reverse(4827)
print()

#____________________________________________________________________________________________________________________

# QUESTION 3!

i = 0
def palindrome(word):
    global i

    if i > len(word)//2:
        i = 0
        return True
    
    if word[i] == word[len(word)-1-i]:
        i += 1
        return palindrome(word)

    else:
        return False

print(palindrome("racecar"))    

#____________________________________________________________________________________________________________________

# QUESTION 5!

store = 0
count = 0
def GCD(n,m):
    global count
    global store
    count += 1
    
    if count > n and count > m:
        return store 
    
    if n % count == 0 and m % count == 0:
        store = count
    
    return GCD(n,m)     

print(GCD(48,18))

#____________________________________________________________________________________________________________________

# QUESTION 6!

count = 1
def check_prime(n):
    global count
    count += 1

    if count == n-1:
        count = 1
        return "True"
    
    if n % count == 0:
        return "False"

    else:
        return check_prime(n)

print(check_prime(7))
print(check_prime(29))
print(check_prime(88))

#____________________________________________________________________________________________________________________

# QUESTION 7!

count = 0
store = ""
def remove_ch(word, ch):
    global count
    global store

    if count == len(word):
        print(store)
        return

    k = word[count]
    count += 1
    
    if k != ch:
        store += k
    
    remove_ch(word, ch)

remove_ch("mississippi", "s")

#____________________________________________________________________________________________________________________

# QUESTION 8!

def binary(n):
    q = n // 2
    r = n % 2

    if n == 0:
        return
    
    number = str(r)
    binary(q)
    print(number, end="")

binary(13)
print()

#____________________________________________________________________________________________________________________

# QUESTION 9!

count = 0
def digit_only(digit):
    list = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    global count

    if count == len(digit):
        count = 0
        return True

    if digit[count] in list:
        count += 1
        return digit_only(digit)
    else:
        return False

print(digit_only("12399876545"))      
print(digit_only("a458976"))  
print(digit_only("50291"))  

#____________________________________________________________________________________________________________________

# QUESTION 10!

def digit_root(n):
    if n < 10:
        return n

    sum = n % 10 + digit_root(n // 10)

    if sum > 10:
        return digit_root(sum)

    return sum

print(digit_root(9875))

#____________________________________________________________________________________________________________________

def print_message(message, n):
    if n == 0:
        return
    print(message)
    print_message(message, n - 1)

print_message("Hello", 3)

#____________________________________________________________________________________________________________________

def even_numbers(n):
    if n < 2:
        return
    even_numbers(n - 2)
    print(n, end=" ")

even_numbers(10)

#____________________________________________________________________________________________________________________

def odd_sum(n):
    if n <= 0:
        return 0
    if n % 2 == 0:
        return odd_sum(n - 1)
    return n + odd_sum(n - 2)

print(odd_sum(7))

#____________________________________________________________________________________________________________________

def count_digit(number, target):
    if number == 0:
        return 0
    if number % 10 == target:
        return 1 + count_digit(number // 10, target)
    return count_digit(number // 10, target)

print(count_digit(52525, 5))

#____________________________________________________________________________________________________________________

def product_digits(number):
    if number < 10:
        return number
    return (number % 10) * product_digits(number // 10)

print(product_digits(234))

#____________________________________________________________________________________________________________________

def first_digit(number):
    if number < 10:
        return number
    return first_digit(number // 10)

print(first_digit(5837))

#____________________________________________________________________________________________________________________

def contains_digit(number, target):
    if number == 0:
        return False
    if number % 10 == target:
        return True
    return contains_digit(number // 10, target)

print(contains_digit(4826, 8))

#____________________________________________________________________________________________________________________

def string_length(word):
    if word == "":
        return 0
    return 1 + string_length(word[1:])

print(string_length("coding"))

#____________________________________________________________________________________________________________________

def count_vowels(word):
    if word == "":
        return 0
    if word[0] in "aeiou":
        return 1 + count_vowels(word[1:])
    return count_vowels(word[1:])

print(count_vowels("education"))











    


