Proceso Feria
	Definir Saldo, C100, C50, C20, C5 Como Entero
	Escribir "Insertar cantidad: " Sin Saltar
	Leer Saldo
	Escribir "Tus ", Saldo, " se puede repartir en " Sin Saltar 
	C100 <- trunc(Saldo/100)
	Si C100 <> 0 Entonces
		Escribir C100," billetes de 100" Sin Saltar
	Fin Si
	Saldo <- Saldo MOD 100
	C50 <- trunc(Saldo/50)
	Si C50 <> 0 Entonces
		Escribir ", ",C50," billete de 50" Sin Saltar
	Fin Si
	Saldo <- Saldo MOD 50
	C20 <- trunc(Saldo/20)
	Si C20 <> 0 Entonces
		Escribir ", ",C20," billetes de 20" Sin Saltar
	Fin Si
	Saldo <- Saldo MOD 20
	C5 <- trunc(Saldo/5)
	Si C5 <> 0 Entonces
		Escribir ", ", C5," monedas de 5 " Sin Saltar
	Fin Si
	Escribir " y ",Saldo MOD 5," monedas de a peso"
FinProceso
