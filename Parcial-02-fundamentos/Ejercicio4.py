# Ejercicio 4

texto = "CANTANDO"

texto_minuscula = texto.lower()

texto_sin_sufijo = texto_minuscula.removesuffix("ando")

indice_t = texto_sin_sufijo.find("t")

print("Texto final:", texto_sin_sufijo)
print("Índice de 't':", indice_t)