import random
choices = ["rock","paper","scissor"]
print("Welcome To Rock,Paper,Scissor Game")
user = input("Enter Your Choice : ").lower()
computer = random.choice(choices)
if(user not in choices):
    print("Please! Enter a valid Choice")
else:
    print(f"You choosen {user} and computer choosen {computer}")
    if(user == computer):
        print("It's a Tie")
    elif(user == 'rock' and computer == 'scissor'):
        print("You won the game")
    elif(user == 'paper' and computer == 'rock'):
        print("You won the game")
    elif(user == 'scissor' and computer == 'paper'):
        print("You won the game")
    else:
        print("You lost the game")
