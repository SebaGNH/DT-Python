
is_old = True
is_licenced = True

if is_old:
    print('Podés manejar')
elif is_licenced:
    print('Si, Podés manejar')
else:
    print('No podés manejar')


# Ternario

es_mayor = 'Es mayor' if is_old else 'No es mayor'
print(es_mayor)


# truthy: Falsey
# Cualquier valor diferente a 0 o la nada es tru

# truthy
print(bool(True))
print(bool(123))
print(bool(1.1))
print(bool(-1))
print(bool([1, 2, 3]))


# Falsey
print(bool(False))
print(bool(0))
print(bool(""))
print(bool([]))
print(bool(None))


# Nada = Null = None en python

# Operadores lógicos
# and === &  > (True and true) > ambos deben ser true

# or === ||  > al menos uno debe ser verdadero

# not === ! (negar) not true


is_admin = False
if not is_admin:  # entonces es true y entra acá, negamos el false
    print("Acceso denegado")
else:
    print("Acceso concedido")

resultado = "Acceso denegado" if not is_admin else 'Acceso consedido'
print(resultado)

# operadores de pertenencia
# in - not in -- Pertenece o no pertenece a ese rango

# es hasta el filo de 9, no incluye al 9
print(9 in range(1, 9))  # False
print(9 not in range(1, 9))  # True


frutas = ['Manzana', 'Banana', 'Pera']
print('Banana' in frutas)  # True - Banana está en las frutas?

print('Mango' not in frutas)  # true  - Mango NO está en las frutas?

sentencia = 'Soy programador de Python, Golan y php'
print('Python' in sentencia)  # true


# is equal > is compara en memoria, el == compara el valor
new_list = []
other_list = []

print(new_list == other_list)  # true
print(new_list is other_list)  # false


# short circuiting

# OR
True or print('hola 1')  # cumple la primer condición y ahí corta
# hola 2 > cumple la segunda condición como true y imprime
False or print('hola 2')

# AND
True and print('hola 3')  # hola 3 > cumple las 2 condiciones
False and print('hola 4')  # no cumple las 2 condiciones


name = False
print(name)  # False
print(name and name.upper())  # False


# Split
numbers_string = '1,2,3'
print(numbers_string.split(','))  # ['1', '2', '3']
