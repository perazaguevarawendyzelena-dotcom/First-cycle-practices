# Ejercicio 12

texto = "ING. Wendy.txt"

sin_sufijo = texto.removesuffix(".txt")

sin_prefijo = sin_sufijo.removeprefix("ING. ")

resultado = sin_prefijo.lower()

print(resultado)