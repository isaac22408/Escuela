def Primera(A):
    for C in str(A).upper():
        if C in ["A","E","I","O","U"]:
            return C
def Consonante(A):
    for C in str(A).upper():
        if C not in ["A","E","I","O","U"]:
            return C
    return "X"
n1 = input ("Primer nombre[*] > ")
if(not n1):
    raise SystemExit("No puede quedar vacio")
n2 = input("Segundo nombre (Puede quedar vacio)>")
if n2 and  (n1.upper() in ["MARIA","MA","MA.","JOSE","J","J."]):
    
    n1=n2
    
a1 = input("Primer apellido[*] >")
if(not a1):
    raise SystemExit("No puede quedar vacio")
a2 = input ("Segundo apellido (Puede quedar vacio >") or "XX"
Año= int(input("Año [1900, 2026][*]>" or 0))
if(Año<1900 )|( Año>2026):
    raise SystemExit("Fuera de rango")
Mes = int(input("Mes [1,12][*]>")or 0)
if(Mes<1)|(Mes>12):
    raise SystemExit("Fuera de rango")
if Mes == 2:
    Limite = 29 if (Año %4==0 and  Año % 100 != 0 or Año % 400 == 0)else 28
elif Mes in [4,6,9,11]:
    Limite = 30
else:
    Limite = 31
Dia = int(input(f"Dia [1, {Limite}][*]") or 0)
if (Dia<1)|(Dia>Limite):
    raise SystemExit("Fuera de rango")
Sexo = input("Sexo {H,M} [*] > ")
if Sexo not in ["H","M"]:
    raise SystemExit("Valor no valido")
Estados = ["AS","BC","BS","CC","CL","CM","CS","CH","DF","DG","GT","GR","HG","JC","MC","MN","MS","NT","NL","OC","PL","QT","QR","SP","SL","SR","TC","TS","TL","VZ","YN","ZS","NE"]
print('''Estados
1 -. AGUASCALIENTES AS
2-. BAJA CALIFORNIA BC
3-. BAJA CALIFORNIA SUR BS
4-. CAMPECHE CC
5-.COAHUILA CL
6-. COLIMA CM
7-. CHIAPAS CS
8-. CHIHUAHUA CH
9-. DISTRITO FEDERAL DF
10-. DURANGO DG
11-. GUANAJUATO GT
12-. GUERRERO GR
13-. HIDALGO HG
14-. JALISCO JC
15-.MEXICO MC
16-. MICHOAC£N MN
17-. MORELOS MS
18-. NAYARIT NT
19-. NUEVO LE”N NL
20-. OAXACA OC
21-. PUEBLA PL
22-. QUER...TARO QT
23-. QUINTANA ROO QR
24-. SAN LUIS POTOSÕ SP
25-. SINALOA SL
26-. SONORA SR
27-.TABASCO TC
28-.TAMAULIPAS TS
29-.TLAXCALA TL
30-. VERACRUZ VZ
31-. YUCATAN YN
32-. ZACATECAS ZS
33-. Ninguna de las anteriores | Fuera del pais NE''')
Estado = int(input("Elige una opcion[*] >"))
if(Estado<1)|(Estado>33):
    raise SystemExit("Opcion no valida")
CURP = (a1[0]+ (Primera(a1[1:]) or "X") +a2[0]+n1[0]).upper()
if CURP in ["BACA","LOCO","BAKA","LOKA","BUEI","LOKO","BUEY","MAME","CACA","MAMO","CACO","MEAR","CAGA","MEAS","CAGO","MEON","CAKA","MIAR","CAKO","MION","COGE","MOCO","COGI","MOKO","COJA","MULA","COJE","MULO","COJI","NACA","COJO","NACO","COLA","PEDA","CULO","PEDO","FALO","PENE","FETO","PIPI","GETA","PITO","GUEI","POPO","GUEY","PUTA","JETA","PUTO","JOTO","QULO","KACA","RATA","KACO","ROBA","KAGA","ROBE","KAGO","ROBO","KAKA","RUIN","KAKO","SENO","KOGE","TETA","KOGI","VACA","KOJA","VAGA","KOJE","VAGO","KOJI", "VAKA","KOJO","VUEI","KOLA","VUEY","KULO","WUEI","LILO","WUEY","LOCA"]:
    CURP = CURP.replace(CURP[1],"X",1)
CURP = CURP +str(Año)[2:] + str(Mes).zfill(2)+str(Dia).zfill(2)
CURP= CURP + Sexo + Estados[Estado-1]+Consonante(a1[1:])+Consonante(a2[1:])+Consonante(n1[1:])
temp = ""
for V in CURP:
    if V == "Ñ":
        temp = temp + "X"
    else:
        temp = temp + V
print(temp)
