correcta = "1234"
intentos_fallidos = 0

clave = input("Ingresa la contraseña: ")

while clave != correcta:
    print("Contraseña incorrecta")
    intentos_fallidos += 1
    clave = input("Intenta de nuevo: ")

print("\nAcceso concedido")

print("Intentos fallidos:")
for i in range(intentos_fallidos):
    print("Intento", i + 1)