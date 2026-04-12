# Ejercicio 10

texto = "Python2026"

es_alfanumerico = texto.isalnum()

if es_alfanumerico:
    texto_minuscula = texto.lower()
    
    texto_separado = texto_minuscula.replace("2026", "")
    
    print("Texto separado:", texto_separado)
else:
    print("El texto no es alfanumérico")