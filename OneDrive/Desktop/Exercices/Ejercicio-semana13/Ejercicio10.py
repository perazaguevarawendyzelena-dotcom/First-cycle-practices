suma = 0
numeros = []

num = int(input("Ingresa un número: "))

while suma <= 100:
    if num >= 0:
        suma += num
        numeros.append(num)
    else:
        print("Número negativo ignorado")
    
    if suma > 100:
        break
    
    num = int(input("Ingresa otro número: "))

print("\nNúmeros válidos ingresados:")
for n in numeros:
    print(n)

print("Suma total:", suma)