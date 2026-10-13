Proceso CuentaNumeros
	Definir Pares, Impares, Ceros, Suma,Multiplicacion, Cuenta, Long, Actual Como Entero
	Cuenta <-0
	Pares <- 0
	Impares<- 0
	Ceros<-0
	Suma <-0
	Long<-0
	Actual<-0
	Multiplicacion<-1
	Escribir "Cuantos numeros quieres tomar en cuenta?"
	Leer Long
	Repetir
		Repetir
			Escribir "Incertar numero(Solo enteros a partir del 0, Escribe -1 para terminar):"	Sin Saltar
			Leer  Actual
			Si Actual < -1 Entonces
				Escribir "Escribe un numero valido"
			FinSi
		Mientras Que Actual < -1
		Si Actual == 0 Entonces
			Ceros <- Ceros + 1
		FinSi
		Si Actual Mod 2 == 0 Y Actual <> 0 Entonces
			Multiplicacion <- Multiplicacion * Actual
			Pares <- Pares + 1
		FinSi
		Si Actual Mod 2 == 1 Entonces
			Suma <- Suma + Actual
			Impares <- Impares + 1
		FinSi
		Cuenta <- Cuenta + 1
	Mientras Que Actual <> -1 Y Long > Cuenta
	Escribir "De los ", Cuenta," numeros "
	Escribir Impares, " fueron Impares"
	Escribir Pares, " fueron pares"
	Escribir "La suma de los impares fue ", Suma
	Escribir "La Multiplicacion de los pares fue ", Multiplicacion
	Escribir "Hubo un total de ", Ceros, " ceros"
FinProceso
