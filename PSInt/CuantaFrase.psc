Proceso CuantaFrase
	Definir Palabra, Letra como cadena
	Definir C, Cuento Como Entero
	Escribir "Palabra= " Sin Saltar
	Leer Palabra
	C<-1
	Cuento<-0
	Mientras C<=Longitud(Palabra) Hacer
		Letra<-Mayusculas(Subcadena(Palabra,C,C))
		Si Letra == "A" o Letra=="E" o Letra == "I" o  Letra == "O" o Letra=="U" Entonces
			Cuento<- Cuento+1
		FinSi
		Escribir "Letra",C,"=",Letra
		C<-C+1
	FinMientras
	Escribir "Hay ",Cuento," vocales"
FinProceso
