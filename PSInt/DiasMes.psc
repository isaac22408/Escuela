Proceso DiasMes
	Definir Mes Como Entero
	Definir Bisiesto Como Entero
	Escribir "Escribe el numero de mes [1, 12]" Sin Saltar
	Leer Mes
	Si 1 <= Mes Y Mes <= 12 Y Mes <> 0 Entonces
		Escribir "Define año" Sin Saltar
		Leer Bisiesto
		Si Mes == 1 O Mes == 3 O Mes == 5 O Mes == 7 O Mes == 8 O Mes == 10 O Mes == 12 Entonces
			Escribir "31 dias"
		SiNo
			Si Mes == 2 Entonces
				Si Bisiesto % 4 == 0 Y Bisiesto % 100 <> 0 Entonces
					Escribir "29 Dias"
				SiNo
					Escribir "28 Dias"
				FinSi
			SiNo
				Escribir "30 Dias"
			FinSi
		FinSi
	FinSi
FinProceso
