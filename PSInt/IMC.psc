Proceso IMC
	Definir Nombre Como Cadena
	Definir  Edad Como Entero
	Definir Peso Como Real
	Definir Altura Como Real
	Definir indice Como Real
	Escribir "Cual es tu nombre? " Sin Saltar
	Leer Nombre
	Si Longitud(Nombre) <> 0 Entonces
		Escribir "Cual es tu edad? " Sin Saltar
		Leer Edad
		Si (Edad >16 Y Edad < 70) Y Edad <>0 Entonces
			Escribir "Cuanto pesas? "Sin Saltar
			Leer Peso
			Si (Peso > 30 Y Peso < 200) Y Peso<>0 Entonces
				Escribir "Cuanto mides? (En metros)"Sin Saltar
				Leer Altura
				Si (Altura>1.5 Y Altura < 2.3) Y Altura<>0 Entonces
					indice <- Peso / (Altura^2)
					Si indice < 19 Entonces
						Escribir Nombre, " pesas poco por tu altura"
					SiNo
						Si indice < 25 Entonces
							Escribir Nombre, " estas en tu peso ideal"
						SiNo
							Escribir Nombre, " pesas mucho"
						FinSi
					FinSi
				SiNo
					Escribir "Unidad equivocada o tus medidas se salen de los estandares de este programa"
				FinSi
			SiNo
				Escribir "Visita tu medico"
			FinSi
		SiNo
			Escribir "Error: Fuera de rango"
		FinSi
	SiNo
		Escribir "Escribi un nombre we no sea vago"
	FinSi
FinProceso
