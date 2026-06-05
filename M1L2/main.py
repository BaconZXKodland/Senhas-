import random

elements = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

cwu = int(input('Insira quantos caracteres a senha terá!'))

password = ""

for i in range (cwu):
    password += random.choice(elements)

print(password)
