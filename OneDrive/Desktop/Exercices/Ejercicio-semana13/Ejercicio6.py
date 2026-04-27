n = int(input("Ingresa un número (0 para salir): "))

while n != 0:
    print("Números primos hasta", n)

    for num in range(1, n + 1):
        if num > 1:
            es_primo = True

            for i in range(2, num):
                if num % i == 0:
                    es_primo = False
                    break

            if es_primo:
                print(num)

    n = int(input("\nIngresa otro número (0 para salir): "))