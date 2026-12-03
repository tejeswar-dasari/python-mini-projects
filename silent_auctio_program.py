import os
print("***Welcome To Silent Auction Program***")
dict1 ={}
def add():
    name = input("What Is Your Name ? : ")
    amount = int(input("Enter Amount To Bid : "))
    dict1[name] = amount
add()
while True:
    other = input("Are There Any Bidders To Bid (Yes/No) : ").lower()
    if(other== "yes"):
        os.system('cls')
        add()
    else:
        maxim = 0
        nam = ''
        for i,j in dict1.items():
            if(j>maxim):
                maxim = j
                nam = i
            elif(j==maxim):
                maxim ='Draw'
                nam = 'No One'
        if(maxim =='Draw' and nam == 'No One') :
            print(f"{nam} got the Bid,because the auction is {maxim}.")
            break
        else:
            print(f"The winner is {nam} with bid amount {maxim}.")
            break