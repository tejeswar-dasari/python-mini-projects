import random
str1 = "1234567890"
str2 = "!@#$%^&*()_+-=`~<>,.;:'/?{|][}"
str3 = "abcdefghijklmnopqrstuvwxyz"
Letter = int(input("Enter How many letters would you like in your password : "))
Symbols = int(input("Enter How many Symbols would you like in your password : "))
Numbers = int(input("Enter How many Numbers would you like in your password : "))
list1 = []
for i in range(Letter):
    a = random.choice(str3)
    list1.append(a)
for j in range(Symbols):
    b = random.choice(str2)
    list1.append(b)
for k in range(Numbers):
    c = random.choice(str1)
    list1.append(c)
random.shuffle(list1)
str5 = ""
for l in list1:
    str5 += l
print(f"The Generated One Time Password is : {str5}")

