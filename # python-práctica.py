# python-práctica

# EJERCICIO 1
#-------------

def control_logica(numero):    
    if numero == 0:
        return("El número es 0")
    elif numero > 0:
        return("El número es positivo")
    else:
        return("El número es negativo")
 

#---------------

# EJERCICIO 2
#-------------

def es_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False    

#---------------

# EJERCICO 3
#-------------

def permiso_para_trabajar(edad):
    return edad >= 18     
    
#---------------

# EJERCICO 4
#-------------

def num_mayor(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
    
#-----------------

# PRUEBAS
#---------------

print(control_logica(4))
print(es_par(8))
print(permiso_para_trabajar(26))
print(num_mayor(3, 13, 9))