notas = []

nota = float(input("Ingresa una nota (-1 para terminar): "))

while nota != -1:
    if 0 <= nota <= 10:
        notas.append(nota)
    else:
        print("Nota inválida, ignorada")
    
    nota = float(input("Ingresa otra nota (-1 para terminar): "))

# calcular promedio con for
suma = 0

for n in notas:
    suma += n

if len(notas) > 0:
    promedio = suma / len(notas)
    print("Promedio:", promedio)
else:
    print("No hay notas válidas")