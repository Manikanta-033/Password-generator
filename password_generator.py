import random
print("Welcome to the password generator!")


letters_list = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
                'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','@','#','$','%','^','&','*','(',')','-','+','=']

Letters=int(input("How many letters would you like in your password ?\n "))
Numbers=int(input("How many numbers would you like in your password ? \n "))
Symbols=int(input("How many symbols would you like in your password ? \n "))

password_list=[]
for i in range(1,Letters+1):
    choice=random.choice(letters_list)
    password_list+=choice
for i in range(1,Numbers+1):
    choice=random.choice(numbers)
    password_list+=choice
for i in range(1,Symbols+1):
    choice=random.choice(symbols)
    password_list+=choice

random.shuffle(password_list)
password=""
for i in password_list:
    password+=i
print(f"Your password is: {password}")



