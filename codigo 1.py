import random
simbolo= "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

contra=int(input("dame la longitud de la contraseña:"))
           
password= ""   
 
for i in range(contra):
    password += random.choice(simbolo)
    
print(password)
            
           