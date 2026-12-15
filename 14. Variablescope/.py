def increase():
    count = 0
    count += 1
    return count
counter = increase()
print(counter)
print(counter)

#_______________________________________________________________________________________________________________________________

def make_counter():
    count = 0
    def increament():
        nonlocal count
        count += 1
        return count
    return increament
counter = make_counter()
print(counter())
print(counter())
print(counter())

#_______________________________________________________________________________________________________________________________


