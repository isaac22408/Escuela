Proceso Gentilicio 
	Definir Nombre Como Cadena 
	Definir Estado Como Entero
	Escribir "Nombre: "Sin Saltar
	Leer Nombre
	Si Longitud(Nombre) <>0 Entonces
		Escribir "Elige una de las siguientes opciones"
		Escribir "1-.Sonora"
		Escribir "2-.Chihuahua"
		Escribir "3-.Baja California Sur"
		Escribir "4-.Baja California "
		Escribir "5-. Tabasco"
		Escribir "6-. Pejelagarto"
		Leer Estado
		Si Estado == 1 Entonces
			Escribir "Sonorence"
		FinSi
		Si Estado == 2 Entonces
			Escribir "Chihuanece"
		FinSi
		Si Estado == 3 Entonces
			Escribir "Sudcaliforniano"
		FinSi
		Si Estado == 4 Entonces
			Escribir "Bajacaliforniano"
		FinSi
		Si Estado == 5 Entonces
			Escribir "Tabasqueño"
		FinSi
		Si Estado == 6 Entonces
			Escribir "Eso no es un estado"
		FinSi
		Si 6 < Estado O Estado <= 0 Entonces
			Escribir "Fuera de rango"
		FinSi
	SiNo
		Escribir "No sea vago"
	FinSi
FinProceso
