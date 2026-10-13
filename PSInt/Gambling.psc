Proceso Gambling
	Definir Dado1 Como Entero
	Definir Dado2 Como Entero
	Definir Decicion Como Entero
	Definir Apuesta Como Entero
	Definir Fusil Como Logico
	Fusil<- Falso
	Escribir "JUEGO DEL 7"
	Escribir "Se lanzaran 2 dados elije si apostar si su suma:"
	Escribir "1-. Su total sera menor de 7"
	Escribir "2-. Su total sera 7(Ariesga mas, gana el triple)"
	Escribir "3-. Su total sera mayor a 7"
	Leer Decicion 
	Si Decicion>3 O Decicion<1 Entonces
		Escribir "NO VALIDO"
	SiNo
		Escribir "Incertar Apuesta:" Sin Saltar
		Leer Apuesta
		Si Apuesta <= 0 Entonces
			Escribir "Cantidad no valida se esperan numeros naturales"
		SiNo
			Dado1 <- Aleatorio(1,6)
			Dado2<- Aleatorio(1,6)
			Si Decicion == 1 Y Dado1+Dado2 < 7 Entonces
				Escribir "Ganaste, salio ", Dado1+Dado2
				Escribir "Ganaste $", Apuesta
				Fusil <- Verdadero
			FinSi
			Si Decicion == 3 Y Dado1+Dado2 > 7 Entonces
				Escribir "Ganaste, salio ", Dado1+Dado2
				Escribir "Ganaste $", Apuesta
				Fusil <- Verdadero
			FinSi
			Si Decicion == 2 Y Dado1+Dado2 == 7 Entonces
				Escribir "Ganaste, salio 7"
				Escribir "Ganaste $", Apuesta * 3
				Fusil <- Verdadero
			FinSi
			Si No Fusil Entonces
				Escribir "Perdiste, salio ", Dado1+Dado2
				Escribir "Perdiste tus $",Apuesta
			FinSi
		FinSi
	FinSi
FinProceso
