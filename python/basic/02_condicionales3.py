"""
vacaciones por antiguedad
pide años de antiguedad y muestra dias de vacaciones segun 
<1=0
<3=3
<5=10
>=5 =15
"""

antiguedad = float(input("Ingrese los años de antigüedad: "))
if antiguedad < 1:
    dias_vacaciones = 0
elif antiguedad < 3:
    dias_vacaciones = 3
elif antiguedad < 5:
    dias_vacaciones = 10
else:
    dias_vacaciones = 15
print(f"Corresponden {dias_vacaciones} días de vacaciones.")
