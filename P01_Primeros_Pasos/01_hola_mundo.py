print('Hola Mundo')


# Comentario


nombreMascota = 'Fufufa'
princesa = 'Princesa'
print(nombreMascota)


# Variable privada arranca con un _

_nombre_privado = 'Carlitos'
print(_nombre_privado)

# Constante > inicia en mayuscula
PI = 3.14
print(PI)


# Tipos de datos
is_true = True

# Lista (Arrays)
lista_numeros = [1, 2, 3, 8]


# Tuplas
tupla_numeros = (1, 2, 3)

# Set
set_numeros = {1, 2, 3}

# Diccionario
diccionario_persona = {
    'name': 'Fufufa',
    'edad': 2,
    'correo': 'correo@correo.com'
}

print(diccionario_persona)
print(type(diccionario_persona))
print(type(is_true))
print(type(lista_numeros))
print(nombreMascota, type(nombreMascota))
print(nombreMascota.upper())


# Todo en Python es un objeto


# Strings
string_multiples_lineas = '''
hola,
mi nombre
es
'''
# String concatenado
print(string_multiples_lineas + diccionario_persona['name'])


# Formating > nos permite poner espacios entre otros, similar a los template strings
formating = f'{diccionario_persona['name']} tiene {lista_numeros[3]} años'
print(formating)  # clg > Fufufa tiene 8 años


# String indexes
print(nombreMascota[0])  # clg > F
print(nombreMascota[-1])  # clg > a # Arranca desde el final, última posición


# [Start:Stop]
print(princesa[2:6])  # clg > ince  # de la 3ra a la 6ta posición


# Como puedo poner mi nombre al revez?
print(princesa[::-1])


# Length
print(len(princesa))


# Conversiones
numero_01 = 100
# clg > <class 'int'> <class 'str'>
print(type(numero_01), type(str(numero_01)))

# Redondeo
print(round(3.1))  # clg > 3


# Funciones incorporadas - Nativas
# Replace
mensaje_metodo = 'Es un buen programador'
nuevo_mensaje_metodo = mensaje_metodo.replace('Es', 'Soy')
print(nuevo_mensaje_metodo)
