
"""
Escribe un programa que pida edad, años de experiencia y si tiene titulo universitario
un candidato es elegible si tiene >=21 años y experiencia >=2 años o titulo. 
muestra elegible o no elegible
"""

edad = int(input("Edad del candidato: "))
experiencia = int(input("Años de experiencia: "))
titulo = input("¿Tiene título universitario? s/n: ").lower()

if edad >= 21 and (experiencia >= 2 or titulo == "s"):
    print("Elegible")
else: 
    print("No elegible")



