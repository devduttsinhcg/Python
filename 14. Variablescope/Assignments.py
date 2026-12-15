def city_name():
    city = "Ahmedabad"
    print(city)

city_name()

#_______________________________________________________________________________________________________________________________

school = "Green Valley School for Children"

def school_name():
    print(school)

school_name()

#_______________________________________________________________________________________________________________________________

if "Python":
    type = "Programming Language"

print(type)

#_______________________________________________________________________________________________________________________________

for i in range(5):
    count = i

print(count)

#_______________________________________________________________________________________________________________________________

# Scope is a part or area where variable is present and can be used. It act as a closed room which store variables which are not accessible to the outside region. 

# Lifetime means duration for which the variable is binded with the object it refers to.

#_______________________________________________________________________________________________________________________________

def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

counter = outer()
print(counter())
print(counter())
print(counter())

#_______________________________________________________________________________________________________________________________

x = 1
def outer():
    x = 2
    def inner():
        x = 3
        print(x)
    inner()
    print(x)

outer()
print(x)

