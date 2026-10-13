Proceso sin_titulo
	Escribir "Agua en el hoyo"
	Definir C1, C2 Como Entero
	Definir Aceptado Como Logico
	Escribir "Input C1: "Sin Saltar
	Leer C1
	Aceptado <- C1>90
	Escribir "Input C2: " Sin Saltar
	Leer C2
	Aceptado <- Aceptado O (C2 > 90)
	Si Aceptado 
		//O (C2 >80 Y C1 > 80)
		Entonces
		Escribir "Aceptado"
	SiNo
		Escribir "Rechazado"
	FinSi
FinProceso
