Proceso semana
	Definir Respuesta Como Entero
	Escribir "Este programa te dira el numero de la semana correspondiente a un numero"
	Escribir "por favor, indique un numero de [1,7]"
	Leer Respuesta
	Si Respuesta <1 o Respuesta > 7 Entonces
		Escribir "Error: se espera un valir de 1 a 7"
	SiNo
		Escribir "El dia ", Respuesta, " es " Sin Saltar
		Si Respuesta==1 Entonces
			Escribir "domingo"
		FinSi
		Si Respuesta==2 Entonces
			Escribir "lunes"
		FinSi
		Si Respuesta==3 Entonces
			Escribir "martes"
		FinSi
		Si Respuesta==4 Entonces
			Escribir "miercoles"
		FinSi
		Si Respuesta==5 Entonces
			Escribir "jueves"
		FinSi
		Si Respuesta==6 Entonces
			Escribir "viernes"
		FinSi
		Si Respuesta==7 Entonces
			Escribir "sabado"
		FinSi
	FinSi
FinProceso
