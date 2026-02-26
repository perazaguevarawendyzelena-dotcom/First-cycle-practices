Algoritmo Restar_Hasta_Uno
		
		Definir numero Como Entero
		Definir resultadoDivision Como Real
		Definir continuar Como Logico
		
		Escribir "Ingrese un numero mayor que 1:"
		Leer numero
		
		continuar <- Verdadero
		
		Repetir
			
			numero <- numero - 1
			resultadoDivision <- numero / 2
			
			Escribir "El numero actual es: ", numero
			Escribir "La mitad del numero actual es: ", resultadoDivision
			
			Si numero <= 1 Entonces
				continuar <- Falso
			FinSi
			
		Hasta Que continuar = Falso
		
		Escribir "El numero ha llegado a 1. Fin del programa."
		
FinAlgoritmo
