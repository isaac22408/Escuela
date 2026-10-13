Proceso Divisores
	Definir Input, Marcador, CantidadDivisores Como Entero
	Marcador<-2
	CantidadDivisores <- 0
	Repetir
		Escribir "Especifica numero"
		Leer Input
		Si Input == 0 Entonces
			Escribir "NO CERO"
		FinSi
	Mientras Que Input == 0
	Mientras  Marcador < Abs(Input) Hacer
		Si Input mod Marcador == 0 Entonces
			Si CantidadDivisores <> 0 Entonces
				Escribir ", "Sin Saltar
			FinSi
			Escribir Marcador Sin Saltar
			CantidadDivisores <- CantidadDivisores +1
		FinSi
		Marcador <- Marcador + 1
	FinMientras
	Escribir " "
	Si CantidadDivisores ==0 Y Input > 0 Entonces
		Escribir "Es primo"
	SiNo
		Escribir "Un total de ",CantidadDivisores, " divisores"
	FinSi
FinProceso
