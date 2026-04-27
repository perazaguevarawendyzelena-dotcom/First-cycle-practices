import random

numero_secreto = random.randint(1, 100)
intentos = []

num = int(input("Adivina el número: "))

while num != numero_secreto:
    intentos.append(num)
    
    if num < numero_secreto:
        print("Es mayor")
    else:
        print("Es menor")
    
    num = int(input("Intenta de nuevo: "))

intentos.append(num)

print("\n¡Correcto!")

print("Intentos realizados:")
for i in intentos:
    print(i)