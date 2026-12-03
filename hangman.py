import random
list1 = ['apple','banana','tiger','cheetah']
stage1 = """
            +----+
            |    |
            O    |
                 |
                 |
           =======
           """
stage2 = """
            +----+
            |    |
            O    |
            |    |
                 |
           =======
           """
stage3 = """
            +----+
            |    |
            O    |
           /|    |
                 |
           =======
           """
stage4 = """
            +----+
            |    |
            O    |
           /|\   |
                 |
           =======
           """
stage5 = """
            +----+
            |    |
            O    |
           /|\   |
           /     |
           =======
           """
stage6 = """
            +----+
            |    |
            O    |
           /|\   |
           / \   |
           =======
           """
hangman = [stage1,stage2,stage3,stage4,stage5,stage6]
a = random.choice(list1)
b = len(a)
list2 = []
for i in range(b):
    c = '_'
    list2.append(c)
print("Welcome To Hangman Game!!")
print("You Have Only 6 Lives.So try to finish the game within 6 lives.Good Luck!!")
print(list2)
d = list(a)
e = len(d)
count = 6
while True:
    second = input("Guess a Letter : ").lower()
    x=0
    for j in range(e):
        if( d[j] == second and list2[j] == '_' ):
            list2.pop(j)
            list2.insert(j,second)
            print(list2)
            x=1
            break
    if(x==0):
            count -=1 
            if(count == 0):
                print(hangman[5])
                print("You Are Out Of Lives,You Lost The Game")
                break
            else:
                print(hangman[5-count])
                print("You Lost one life")
    if(list2 == d):
        print(str(list2))
        print("You Won The Game!!")
        break