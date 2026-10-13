Proceso Mayor_edad
	Definir Nombre Como Cadena
	Definir Edad Como Entero 
	Escribir "Como te llamas? " Sin Saltar
	Leer Nombre
	Si Longitud(Nombre)==0 Entonces
		Escribir "Este campo no puede quedar vacio"
	SiNo
		Escribir "Cual es tu edad? " Sin Saltar 
		Leer Edad
		Si Edad == 18 Entonces
			Escribir "Hola ", Nombre, " ahora eres mayor de edad."
		SiNo
			Escribir "Hola ", Nombre, " tienes ", Edad, " años."
		FinSi
	FinSi
FinProceso