Proceso sin_titulo
	Definir  year Como Entero
	Escribir "Pon año: "Sin Saltar
	Leer year
	Si year mod 4 == 0 Y year mod 100 <> 0 O year mod 400 == 0 Entonces
		Escribir "El año ", year, "Es bisiesto"
	SiNo
		Escribir "No es año Bisiesto"
	FinSi
FinProceso
