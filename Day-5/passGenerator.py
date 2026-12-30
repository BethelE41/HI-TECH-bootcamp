# program that generates random password for user based on their wish
import random

letters=['a','b','c','d','e','f','i','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A',' B' ,'C' ,'D',' E' ,'F ','G ','H' ,'I' ,'J', 'K', 'L' ,'M ','N' ,'O','P','Q' ,'R ''S','T','U','V' ,'W ','X', 'Y ','Z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','@','#','$','^','&','*','(',')','+','?']
print("Welcome to password generator!")
no_letter=int(input("How many letters do you want in your password? "))
no_number=int(input("how many numbers do you want in your password? "))
no_symbols=int(input("how many symbols do you want in your password? "))
# password=""
# for char in range(1,no_letter+1):
#      password+=random.choice(letters)

# for no in range(1,no_number+1):
#      password+=random.choice(numbers)

# for symbol in range(1,no_symbols+1):
#     password+=random.choice(symbols)

# print(f'your password is :  {password}')

# hard level
passwordList=[]
for char in range(1,no_letter+1):
     passwordList+=random.choice(letters)

for no in range(1,no_number+1):
     passwordList+=random.choice(numbers)

for symbol in range(1,no_symbols+1):
    passwordList+=random.choice(symbols)
# print(f'your password is :  {passwordList}')

random.shuffle(passwordList)
# print(f'your password is :  {passwordList}')
password=""
for char in passwordList:
     password+=char
print(f'your password is :  {password}')