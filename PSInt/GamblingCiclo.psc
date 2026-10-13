Proceso Gambling
	Definir Dado1 Como Entero
	Definir Dado2 Como Entero
	Definir Decicion Como Entero
	Definir Apuesta Como Entero
	Definir Fusil Como Logico
	Definir Founds Como Entero
	Definir Primero Como Logico
	Definir ROUND Como Entero	
	Definir Victorias Como Entero
	Definir Perdidas Como Entero
	Definir Continuar como Logico
	Definir SiONo como Cadena
	Primero<-Verdadero
	ROUND<-0
	Victorias <-0
	Perdidas<-0
	Repetir 
		Repetir
		Si Primero Entonces
			Escribir "JUEGO DEL 7"
			Escribir "Monto Inicial = 100"
			Founds <- 100
			Escribir "Se lanzaran 2 dados elije si apostar si su suma:"
			Primero <- Falso
		SiNo
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir " "
			Escribir "ELIGE"
		FinSi
		Escribir "1-. Su total sera menor de 7"
		Escribir "2-. Su total sera 7(Ariesga mas, gana el triple)"
		Escribir "3-. Su total sera mayor a 7"
		Escribir "9-. Ver Estadisitcas"
		Leer Decicion 
		Si (Decicion>3 O Decicion<1) Y Decicion <> 9 Entonces
			Escribir "NO VALIDO"
		FinSi
		Si Decicion == 9 Entonces
			Escribir "Fondos: ", Founds
			Escribir "Cantidad de rondas: ",ROUND
			Escribir "Rondas Ganadas: ", Victorias
			Escribir "Rondas Perdidas ", Perdidas
		FinSi
		Mientras Que Decicion>3 O Decicion<1
		Repetir
		Escribir "Incertar Apuesta:" Sin Saltar
		Leer Apuesta
		Si Apuesta <= 0 Entonces
			Escribir "Cantidad no valida se esperan numeros naturales"
		FinSi
		Si Apuesta > Founds
			Escribir "NO PUEDES GASTAR DINERO QUE NO TIENES"
		FinSi
		Mientras Que Apuesta <= 0 Y Apuesta <= Founds
			Fusil<- Falso
			Dado1 <- Aleatorio(1,6)
			Dado2<- Aleatorio(1,6)
			Si (Decicion == 3 Y Dado1+Dado2 > 7) O (Decicion == 1 Y Dado1+Dado2 < 7) Entonces
				Escribir "Ganaste, salio ", Dado1+Dado2
				Escribir "Ganaste $", Apuesta
				Fusil <- Verdadero
				Founds<-Founds+Apuesta
				Victorias<-Victorias+1
			FinSi
			Si Decicion == 2 Y Dado1+Dado2 == 7 Entonces
				Escribir "Ganaste, salio 7"
				Escribir "Ganaste $", Apuesta * 3
				Founds <- Founds + (Apuesta*3)
				Fusil <- Verdadero
				Victorias<-Victorias +1 
			FinSi
			Si No Fusil Entonces
				Escribir "Perdiste, salio ", Dado1+Dado2
				Escribir "Perdiste tus $",Apuesta
				Founds <- Founds - Apuesta
				Perdidas<- Perdidas +1
			FinSi
			ROUND<-ROUND+1
			Escribir "Ahora tienes ", Founds
			Si Founds <> 0 Entonces
				Repetir
				Escribir "Continuar?"
				Escribir "(Si,No)"Sin Saltar
				Leer SiONo
				Si SiONo <> "Si" Y SiONo <> "No" Entonces
					Escribir "ESCRIBE UNA OPCION"
				FinSi
				Si SiONo == "Si" Entonces
					Continuar<- Verdadero
				FinSi
				Si SiONo == "No" Entonces
					Continuar<- Falso
				FinSi
				Mientras Que SiONo <> "Si" Y SiONo <> "No"
			FinSi

		Mientras Que Founds > 0 Y Continuar 
		Si Founds <> 0 Entonces
			Escribir "Escapaste con ",Founds
		SiNo
			Escribir "Escapaste con las manos vacias"
		FinSi
FinProceso
