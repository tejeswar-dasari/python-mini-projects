b=0
e=''
k = ''
while True:
    what_to_do = input("Enter encrypt for Encryption and decrypt for Decryption : ").lower()
    if(what_to_do =='encrypt'):
        a = input("Enter a Word To Encrypt : ")
        b = int(input("Enter Shift key : "))
        e = ''
        for i in a:
            c = ord(i)
            d = c+b
            e += chr(d)
        print(f"The encrypted Word is : {e}")
    if(what_to_do == 'decrypt'):
        f = int(input("Enter the shift key to decrypt : "))
        if(b == f):
            for j in e:
                g = ord(j)
                h = g-b
                k += chr(h)
            print(k)
            k =''
            b=0
        else:
            print("Bro! This is wrong")
            break