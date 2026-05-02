import random
def generate_password(length):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    while True:
        password = ""
        for i in range(length):
            
            # aB1!@#
            
            password += random.choice(characters)
            # for i in password:
        if any(i.islower() for i in password) and any(i.isupper() for i in password) and any(i in "0123456789" for i in password) and any(i in "!@#$%^&*()" for i in password):
            return password
length=int(input("Enter the length of the password:"))
if length>=4:
    print(generate_password(length))
else:
    print("Password length should be at least 4 characters to include all character types.")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
# for loop range 
# a 
# aB
# aB1
# aB11
# aB11!
# if   t t t t........t
# return T terminate