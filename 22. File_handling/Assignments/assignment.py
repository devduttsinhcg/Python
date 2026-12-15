# with open('student.txt', 'w', encoding='utf-8') as file:
#     name = input("Enter the name:- ")
#     file.write(name)

#_______________________________________________________________________________________________________________________________

with open("message.txt", "r", encoding="utf-8") as file:
    print(file.read())

#_______________________________________________________________________________________________________________________________

with open("subject.txt", "r", encoding="utf-8") as file:
    print(file.readline())
    print(file.readline())

#_______________________________________________________________________________________________________________________________

with open("colors.txt", "r", encoding="utf-8") as file:
    print(file.readlines())

#_______________________________________________________________________________________________________________________________

# with open('student.txt', 'a', encoding='utf-8') as file:
#     name = input("Enter the name:-")
#     file.write(f"\n{name}")

#_______________________________________________________________________________________________________________________________

with open('notes.txt', 'r', encoding='utf-8') as file:
    print("Total lines : ",len(file.readlines()))

#_______________________________________________________________________________________________________________________________

with open('story.txt', 'r', encoding='utf-8') as file:
    text = file.read()
    words = text.split()
    print(len(words))

#_______________________________________________________________________________________________________________________________

with open('marks.txt', 'r', encoding='utf-8') as file:
    string = file.read()
    list1 = string.split()
    total = 0
    for i in list1:
        total += int(i)
    print("Total :",total)
    print("Average :",total/3)    

#_______________________________________________________________________________________________________________________________

with open('source.txt', 'r', encoding='utf-8') as file:
    text = file.read()
    with open('destination.txt', 'w', encoding='utf-8') as file:
        file.write(text)

#_______________________________________________________________________________________________________________________________

with open('../new.txt', 'r', encoding='utf-8') as file:
    print(file.read())

#_______________________________________________________________________________________________________________________________

with open('numbers.txt', 'r', encoding='utf-8') as file:
    list2 = file.readlines()
    even =[]
    odd =[]

    for i in list2:
        num = i

        if int(num) % 2 == 0:
            even.append(num)
            with open('even.txt', 'w', encoding='utf-8') as file:
                file.writelines(even)

        else:
            odd.append(num)
            with open('odd.txt', 'w', encoding='utf-8') as file:
                file.writelines(odd)

#_______________________________________________________________________________________________________________________________

with open('raw.txt', 'r', encoding='utf-8') as file:
    hello = file.read().split("\n")
    output = []
    for i in hello:
        if i.strip() != "":
            output.append(f"{i}\n")

    with open('clean.txt', 'w', encoding='utf-8') as file:
        file.writelines(output)

#_______________________________________________________________________________________________________________________________

with open('marks1.txt', 'r', encoding='utf-8') as file:
    text1 = file.readlines()
    with open("result.txt","w",encoding="utf-8") as file:
        for i in text1:
            text2 = i.split()
        
            if int(text2[1]) >= 40:
                file.write(f"{text2[0]} Pass\n")

            else:
                file.write(f"{text1[0]} Fail\n")       

#_______________________________________________________________________________________________________________________________

