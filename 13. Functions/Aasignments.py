def greet():
    print("Hello, Python!")

greet()

#_______________________________________________________________________________________________________________________________

def show_name():
    print("Devdutt")

show_name()
show_name()
show_name()

#_______________________________________________________________________________________________________________________________

def print_line():
    print("---------------------")

print_line()
print("Functions")
print_line()

#_______________________________________________________________________________________________________________________________

def show_rules():
    print("Silent")
    print("Dicipline")
    print("Manner")

show_rules()

#_______________________________________________________________________________________________________________________________

def show_square():
    print("****")
    print("****")
    print("****")
    print("****")

show_square()

#_______________________________________________________________________________________________________________________________

def show_menu():
    print("Pizza")
    print("Burger")
    print("Pasta")

show_menu()

#_______________________________________________________________________________________________________________________________

def morning_message():
    print("Good Morning")

def eveining_message():
    print("Good Evening")

eveining_message()
morning_message()

#_______________________________________________________________________________________________________________________________

def show_student_card ():
    print("ID Card")
    print("Mohit")
    print("112334")

show_student_card()

#_______________________________________________________________________________________________________________________________

def print_numbers():
    print("1")
    print("2")
    print("3")
    print("4")
    print("5")

print_numbers()
print_numbers()

#_______________________________________________________________________________________________________________________________

def show_patterns():
    print("*")
    print("* *")
    print("* * *")

show_patterns()
show_patterns()
#_______________________________________________________________________________________________________________________________

def show_header():
    print("Header report")

def show_body():
    print("Body report")

def show_footer():
    print("Footer report")

show_header()
show_body()
show_footer()

#_______________________________________________________________________________________________________________________________

def show_seperator():
    print("====================")

show_seperator()

#_______________________________________________________________________________________________________________________________

def step_one():
    print("One")

def step_two():
    print("Two")

def step_three():
    print("Three")

step_three()
step_one()
step_two() 

#_______________________________________________________________________________________________________________________________

def show_table_heading():
    print("Name")
    print("Language")

show_table_heading()

#_______________________________________________________________________________________________________________________________

def star():
    print("****")

star()
star()    
star()    
star()    

#_______________________________________________________________________________________________________________________________

def show_welcome():
    print("Welcome to CodingGita")
    print("course name: Python")

show_welcome()

#_______________________________________________________________________________________________________________________________

def show_help():
    print("+")
    print("-")
    print("/")
    print("//")
    print("%")

show_help()

#_______________________________________________________________________________________________________________________________

def opening_line():
    print("Hello")

opening_line()

def closing_line():
    print("World")

closing_line()

#_______________________________________________________________________________________________________________________________

def print_box():
    print("""Hello
             My name is
             Anthony gonsalvis""")

print_box()
print_box()

#_______________________________________________________________________________________________________________________________

def title():
    print("Welcome to CodingGita")

def menu():
    print("1 for python/n 2 for javascript/n 3 for html-css/n 4 for figma")

def closing_message():
    print("See you soon")

title()
menu()
closing_message()

#_______________________________________________________________________________________________________________________________

def greet():
    print("Hello")

#_______________________________________________________________________________________________________________________________

def welcome():
    print("Welcome")

welcome()

#_______________________________________________________________________________________________________________________________

# show()

# def show():                 this code raises an error function is called before it is defined so for python as it reads code line by line when it reads show() it shows error.
#     print("Hello")


#---------------------------------------------------------correct code

def show():
    print("Hello")

show()

#_______________________________________________________________________________________________________________________________

def print_report():
    print("Report")

print_report()

#_______________________________________________________________________________________________________________________________

# def a():
#     print("A")

# def b():
#     print("B")

# a()
# b()
# a()

#------------------------------------------------Answer = A B A

#_______________________________________________________________________________________________________________________________

def message():
    print("Python")

message()
message()
message()
message()

# Function body runs 4 times as it is being called for 4 times

#_______________________________________________________________________________________________________________________________

def example():
    print("One")
    print("Two")

print("Three")

# Line one and two belong to the functuioon body

#_______________________________________________________________________________________________________________________________

_f = "f"
Do_task = "coding"
student_details = "name , roll.no, phone number"
x_1 = "Pizza"

#_______________________________________________________________________________________________________________________________

def add(a, b):
    print(f"Addition = {a+b}")

def sub(a, b):
    print(f"Subtraction = {a-b}")    

add(90,10)

#_______________________________________________________________________________________________________________________________

def muliplication(a, b):
    print(f"Multiplication = {a*b}")

print(10*2)
muliplication(10, 2)

#_______________________________________________________________________________________________________________________________

#---------------------------------------------------------SCOPE-----------------------------------------------------------------
#_______________________________________________________________________________________________________________________________

def welcome():
    print("Welcom to python")

welcome()

#_______________________________________________________________________________________________________________________________

def greet(name):
    print("Hello", name)

greet("Devdutt")

#_______________________________________________________________________________________________________________________________

def show_number(number):
    number += 1
    print(number)

show_number(6)

#_______________________________________________________________________________________________________________________________

def add(a,b):
    print( a + b)

add(9,10)

#_______________________________________________________________________________________________________________________________

def square(number):
    print(number**2)

square(3)

#_______________________________________________________________________________________________________________________________

def is_even(number):
    if number % 2 == 0:
        print(True)
    else:
        print(False)

is_even(9)
#_______________________________________________________________________________________________________________________________

def get_full_name(first_name, last_name):
    print(first_name, last_name)

get_full_name("Devduttsinh", "Solanki")

#_______________________________________________________________________________________________________________________________

def introduce(name, city="Pune"):
    print(name, city)

introduce( "Devdutt")
introduce("Devdutt", "Gandhinagar")

#_______________________________________________________________________________________________________________________________

def subtract(a, b):
    print(a-b)

subtract(10,4)

#_______________________________________________________________________________________________________________________________

def get_max_min(a, b):
    print("larger value =", a, "Minimum value =", b)

get_max_min(10,2)

#_______________________________________________________________________________________________________________________________

#---------------------------------------------------------INTERMEDIATE----------------------------------------------------------
#_______________________________________________________________________________________________________________________________

def calculate(a,b):
    print("Addition:", a+b)
    print("Subtraction:", a-b)
    print("Multiplication:", a*b)
    print("Division:", a/b)

calculate(45,89)

#_______________________________________________________________________________________________________________________________

def count_digits(number):
    return len(str(number))

print(count_digits(99876))

#_______________________________________________________________________________________________________________________________

def classify_number(number):
    if number > 0:
        print("Positive")
    elif number == 0:
        print("Zero")
    else:
        print("Negative")
#_______________________________________________________________________________________________________________________________

def calculate_total(price, quantity=1):
    print("Total price =", price*quantity)

calculate_total(100, 5)

#_______________________________________________________________________________________________________________________________

def create_email(username, domain="example.com"):
    print(username,"=", domain)

create_email("Devdutt", "devduttsinhsolanki@gmail.com")

#_______________________________________________________________________________________________________________________________

def format_name(first, last, uppercase=False):
    if uppercase:
        print(first.upper(),last.upper())

format_name("Devduttsinh","Solanki", 0)

#_______________________________________________________________________________________________________________________________

def percentage(marks, total = 100):
    print("Percentage =", (marks/total)*100)

percentage(440, 500) 

#_______________________________________________________________________________________________________________________________

def convert_minutes(minutes, seconds_per_minute=60):
    print("Total seconds =", minutes*seconds_per_minute)

convert_minutes(56)

#_______________________________________________________________________________________________________________________________

def student_details(name, age, city):
    print(name, age, city)

student_details( age=28, city="Mumbai", name ="Ashish")

#_______________________________________________________________________________________________________________________________

def bill(items, quantity, price=100):
    print("Bill Amount:", quantity*price)

bill(items="Grocery",quantity=45, price = 300)

#_______________________________________________________________________________________________________________________________

def analyze_number(number):
    print(number)

    if number % 2 ==0:
        print("Even")
    else:
        print("Odd")

    print(len(str(number)))

#_______________________________________________________________________________________________________________________________

def calculate_stats(a, b, c):
    if a > b and a > c and b > c:
        print(a, "is the largest number.")
        print(c, "is the smallest number")           
    if a > b and a > c and c > b:
        print(a, "is the largest number.")
        print(b, "is the smallest number")
    if b > a and b > c and a > c:
        print(b, "is the largest number.")
        print(c, "is the smallest number")
    if b > a and b > c and c > a:
        print(a, "is the largest number.")
        print(a, "is the smallest number")
    if c > b and c > a and b > a:
        print(c, "is the largest number.")
        print(a, "is the smallest number")
    if c > b and c > a and a > b:
        print(c, "is the largest number.")
        print(b, "is the smallest number")

    sum = a + b + c
    print("Sum of three numbers = ", sum)
        
calculate_stats(10,20,30)

#_______________________________________________________________________________________________________________________________



