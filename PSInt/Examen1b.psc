Proceso Examen1b
	Definir N, Control Como Entero
	Control <- 0
	Escribir "Insertar numero: " Sin Saltar
	Leer N
	Si N <> 0 Entonces
		Escribir "Tabla de ",N
		Mientras Control < 10 Hacer
			Control<- Control +1
			Escribir N, "x", Control,"=", N* Control
		FinMientras
	SiNo
		Escribir "No se aceptan los 0"
	FinSi
	
FinProceso
