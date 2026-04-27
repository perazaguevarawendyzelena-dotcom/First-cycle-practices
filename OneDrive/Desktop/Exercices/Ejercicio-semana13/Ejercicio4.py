suma = 0
impares = []

num = int(input("Ingresa un número (0 para terminar): "))

while num != 0:
    if num % 2 != 0:
        suma += num
        impares.append(num)
    
    num = int(input("Ingresa otro número (0 para terminar): "))

print("\nNúmeros impares ingresados:")
for n in impares:
    print(n)

print("Suma de impares:", suma)