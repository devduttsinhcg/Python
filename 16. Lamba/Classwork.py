check = lambda a, *args, **kwargs : "Positive" if a > 0 else "Negative" if a < 0 else [args,kwargs]

print(check(0,45,67,56,78,98, b="78"))

# word= ["Banana", "Azzz", "Apple"]
# result = sorted( word, key = lambda i : len(i))

# print(result)

word = "python"
result = map(lambda ch: ch.upper(), word)
print("".join(result))


word = "education"
result = filter(lambda ch: ch in "aeiou", word)
print("".join(result))


multipy = lambda n,m : n*m
print(multipy(44,5))


cube = lambda i : i**3
print(cube(3))


check = lambda a : "Positive" if a > 0 else "Negative" if a < 0 else "Zero"
print(check(0))




