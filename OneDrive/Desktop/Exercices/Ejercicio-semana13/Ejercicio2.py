positivos = 0
negativos = 0

num = int(input("Ingresa un número (0 para terminar): "))

while num != 0:
    if num > 0:
        positivos += 1
    elif num < 0:
        negativos += 1
    
    num = int(input("Ingresa otro número (0 para terminar): "))

print("\nResumen:")

# usamos for solo para mostrar resultados (como pide el ejercicio)
for i in range(1):
    print("Cantidad de positivos:", positivos)
    print("Cantidad de negativos:", negativos)