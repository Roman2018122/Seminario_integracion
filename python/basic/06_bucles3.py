"""
Pide numero de empelados 
cada empleado solicita nombre y salario
determina quien tiene el mayor salario y muestralo

"""

num_empleados = int(input("Ingresa el número de empleados: "))
max_salario = 0
empleado_con_max_salario = ""

for i in range(num_empleados):
    nombre = input(f"Ingresa el nombre del empleado {i + 1}: ")
    salario = float(input(f"Ingresa el salario de {nombre}: "))
    
    if salario > max_salario:
        max_salario = salario
        empleado_con_max_salario = nombre

print(f"El empleado con el mayor salario es {empleado_con_max_salario} con un salario de {max_salario:.2f}.")
