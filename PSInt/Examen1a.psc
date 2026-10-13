Proceso Examen1a
	//El programa debe solicitar:
	Definir Edad, Cuota, Tipo como Entero
	Definir Nombre, SiONo Como Cadena
	Cuota<-600
	Escribir "Escribe tu nombre: " Sin Saltar
	Leer Nombre
	Escribir "Escribe tu edad: " Sin Saltar
	Leer Edad
	Repetir
		Escribir "Tipos membresias:"
		Escribir "1: Basica Cuota de 600, Beneficios: ..."
		Escribir "2: Plus Cuota de 750, Beneficios: ..."
		Escribir "3: Premium Cuota de 900, Beneficios: ..."
		Escribir "Elige una opcion: "Sin Saltar
		Leer Tipo
		Si Tipo >3 O Tipo < 1 Entonces
			Escribir "Tipo de membresía incorrecto"
		FinSi
	Mientras Que Tipo >3 O Tipo < 1 
	Repetir		
		Escribir "Quieres clases especiales?(Si o No) " Sin Saltar
		Leer SiONo
		Si Minusculas(SiONo) <> "si" Y Minusculas(SiONo) <> "no" Entonces
			Escribir "Pero escribi bien"
		FinSi
	Mientras Que Minusculas(SiONo) <> "si" Y Minusculas(SiONo) <> "no"
	Si Tipo == 2 Entonces
		Cuota<-750
	FinSi
	Si Tipo == 3 Entonces
		Cuota<- 900
	FinSi
	Si Minusculas(SiONo) == "si" Entonces
		Cuota<- Cuota+200
	FinSi
	Si Edad < 18 Entonces
		Cuota<- Cuota * 0.80
		Escribir "Se aplico descuento para menores"
	FinSi
	Si Edad >= 60 Entonces
		Cuota<- Cuota*0.75
		Escribir "Se aplico descuento para personas mayores"
	FinSi
	Escribir "Cuota mensual total sera ",Cuota
	//Según el tipo de membresía:
	//Básica: no aumenta la cuota.
	//Plus: aumenta $150.
	//Premium: aumenta $300.
		//Si desea clases especiales, se agregan $200.
			//Si el cliente tiene menos de 18 años, recibe un 20% de descuento.
				//Si tiene 60 años o más, recibe un 25% de descuento.
					
					//El descuento por edad se aplica después de sumar todos los cargos adicionales.
					//Si la membresía no está entre 1 y 3, debe mostrar "Tipo de membresía incorrecto".
						//El programa debe mostrar el total mensual a pagar.
FinProceso
