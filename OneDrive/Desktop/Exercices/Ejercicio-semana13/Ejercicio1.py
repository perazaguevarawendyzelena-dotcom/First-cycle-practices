n = int(input("Ingresa un número (0 para salir): "))

while n != 0:
    print("Números pares usando for:")
    
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i)
    
    n = int(input("\nIngresa otro número (0 para salir): "))