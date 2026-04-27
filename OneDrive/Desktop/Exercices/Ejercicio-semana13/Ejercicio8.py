n = int(input("Ingresa un número (0 para salir): "))

while n != 0:
    for i in range(1, n + 1):
        if i % 2 != 0:  # solo filas impares
            print("*" * i)
    
    n = int(input("\nIngresa otro número (0 para salir): "))