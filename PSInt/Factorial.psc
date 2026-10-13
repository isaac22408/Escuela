Proceso Factorial
	Definir Input, Factor ,Resultado Como Entero
	Factor<-1
	Resultado<-1
	Repetir
		Escribir "Escribe el numero del cual quieres su factorial"
		Leer Input
		Si Input < 0 Entonces
			Escribir "Introduce un numero entero mayor o igual a 0"
		FinSi
	Mientras Que Input<0
	Mientras Factor < Input
		Factor <- Factor+1
		Resultado <- Factor*Resultado
	FinMientras
	Escribir "Factorial de ",Input," es ", Resultado
FinProceso
