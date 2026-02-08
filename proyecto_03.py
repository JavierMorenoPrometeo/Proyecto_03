""" 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados."""

def contar_letras (texto):
    """Función para contar las letras de una cadena de texto.

    Args:
        texto (str): cadena de texto

    Returns:
        dict: diccionario con las letras de la cadena y la cantidad de veces que aparece cada una
    """
    frecuencia = {}
    for letra in texto:
        if letra == " ":
            continue
        elif letra in frecuencia:
            frecuencia[letra] +=1
        else:
            frecuencia[letra] =1
    return frecuencia 

print(contar_letras("esternocleidomastoideo"))

"""2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().
"""

def dobles(lista):
    """ Multiplica * 2 una lista de numeros y los devuelve

    Args:
        lista (list): lista de numeros con los que operar

    Returns:
        list: lista de numeros despues de multiplicarlos * 2
    """
    numeros = map(lambda x : x * 2, lista)
    return list(numeros)

print(dobles([1,5,36,32,1,67,98,64]))

""" 3.Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
"""
def buscador(palabras, objetivo):
    """Encuentra coincidencias y las añade a una lista

    Args:
        palabras (list): lista en la que buscar 
        objetivo (str): palabra a encontrar

    Returns:
        list: lista de coincidencias
    """
    coincidencias = []

    for palabra in palabras:
        if objetivo in palabra:
            coincidencias.append(palabra)
    return coincidencias

print(buscador(("perro", "casa", "caseta", "laura", "escasa"), "casa"))

""" 4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().
"""

def diferencia (lista_1, lista_2):

    """Función que resta cada posición de una lista con otra
Utilizamos lambda para simplificar el codigo.

    Returns:
        list: lista de la diferencia entre las 2 listas.
    """
    resultado = map(lambda x, y: x - y, lista_1, lista_2)
    return list(resultado)

print(diferencia([5, 3, 7], [2, 1, 5]))

""" 5. Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.
"""
def nota_final(lista_notas, nota_aprobado = 5):
    """Función para calcular la media de una lista de numeros y arrojar si está aprobado o suspenso.
        En la función media sacamos la media de las notas, luego con los operadores de comparación comparamos la media con la nota minima para mostrar si está aprobado o suspenso.

    Args:
        lista_notas (float): lista de notas
        nota_aprobado (float, optional): nota mínima para aprobar. Por defecto es 5.

    Returns:
        tuple: tupla que muestra la nota media y el estado. 
    """
    def media(notas):
        return sum(notas) / len(notas) 
    
    media_calculada = media(lista_notas)

    if media_calculada >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
    return (media_calculada, estado)

print(nota_final([6.7, 4.2, 8]))

""" 6. Escribe una función que calcule el factorial de un número de manera recursiva.
"""
def factorial(num):
    """Función para calcular el factorial de un numero de manera recursiva.
    Usa el if como caso base para detener la recursión y que no sea infinita

    Args:
        num (int): numero al que calcular su factorial

    Returns:
        int: resultado de la operación
    """
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num - 1)
    
print(factorial(8))

""" 7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().
"""

def tupla_a_string(lista_tuplas):
    """Función que convierte tuplas en strings.
    Cada tupla se vonvierte enm string uniendo sus elementos con un espacio. 

    Args:
        lista_tuplas (list): lista de tuplas a convertir en lista de strings

    Returns:
        list: Lista de strings resultante
    """
    return list(map(lambda tupla: " ".join(tupla), lista_tuplas))
print(tupla_a_string([("Hola", "Antonio"), ("espero", "que"), ("tengas", "un"), ("día", "Genial")]))


""" 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.
"""
def division():
    """Función que divide 2 numeros que deberá introducir el usuario. Controlamos los fallos de dividir por 0 con ZeroDivisionError y meter otro tipo de dato con Value Error.
    """
    try:
        num1 = float(input(f"Introduce el dividendo:"))
        num2 = float(input(f"Introduce el divisor:"))
        resultado = num1 / num2
    except ValueError:
        print("Error: Valor introducido no númerico")
        return
    except ZeroDivisionError:
        print("Error: no se puede dividir por 0")
        return
    else:
        print("Resultado de la división :", resultado)
division()

""" 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().
"""
def mascotas_legales(lista_mascotas):
    """Función que compara una lista de animales con una lista de prohibidos excluyendo los que coinciden.

    Args:
        lista_mascotas (list): lista de mascotas que comprobar si son legales

    Returns:
        list: mascotas que si son legales
    """
    mascotas_prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    
    def legal(mascota):
        return mascota not in mascotas_prohibidas
    resultado = filter(legal, lista_mascotas)
    return list(resultado)
    
print(mascotas_legales(["Perro", "Tigre", "Gato", "Pez", "Mapache"]))
 
""" 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
"""
def promedio (lista_numeros):
    """Función para sacar el promedio de una lista de numeros que da el error si la lista esta vacía.

    Args:
        lista_numeros (list): lista de numeros de la que queremos sacar su promedio

    Raises:
        ValueError: Salta al meter una lista vacía.

    Returns:
        num: Promedio de la lista
    """
    if lista_numeros == []:
        raise ValueError ("No se puede calcular la media de una lista vacía")
    else:
        return sum(lista_numeros) / len(lista_numeros)

print(promedio([3, 2, 1]))

""" 11.Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente."""

def edad_usuario():
    """Función para saber la edad del usuario, saltan errores por el tipo de dato erroneo o por poner int negativos o de más de 120

    Raises:
        ValueError: Error por introducir un tipo de dato que no sea int
        ValueError: Error por poner num negativos o de mas de 120
    
    Si se cumplen las condiciones sale por consola la edad del usuario.
    """
    try: 
        edad = int(input("Introduce tu edad: "))
    except ValueError:
        raise ValueError("Solo se aceptan números")
    if edad < 0 or edad > 120:
        raise ValueError ("No puedes tener menos de 0 años ni me creo que tengas más de 120!")
    print (f"Tu edad es {edad}")

edad_usuario()

""" 12. Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map()."""

def longuitudes(frase):
    """Función que recorre una frase, la separa por palabras y te entrega una lista con la longitud de cada palabra

    Args:
        frase (str): frase para comprobar la longitud de sus palabras

    Returns:
        list: longitud de cada frase
    """
    lista = frase.split()

    longitud = map(len, lista)

    return list(longitud)

print(longuitudes("hola caracola"))

""" 13. Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map()."""

def lettering(caracteres):
    """Función para seleccionar las letras de un conjunto de caracteres y separar las letras no repetidas en mayusculas y minusculas.
    Separamos las letras repetidas con el for, usamos upper y lower para alternar las letras.

    Args:
        caracteres (str): conjunto de caracteres

    Returns:
        list: Lista de tuplas con las letras en mayusculas y minusculas
    """
    letras_unicas = []
    for letra in caracteres:
        if not letra in letras_unicas:
            letras_unicas.append(letra)
    def mayus_minus (letra):
        mayus= letra.upper()
        minus = letra.lower()
        return (mayus, minus)
    resultado = list(map(mayus_minus, letras_unicas))

    return resultado 

print(lettering("Que locura mas rara"))

""" 14. Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter()."""

def iniciales(lista, letra):
    """Función que muestra las palabras que empiezan por la letra elegida 

    Args:
        lista (list): lista de palabras
        letra (str): letra elegida para ser la inicial de las palabras mostradas
    
    Return: list: lista de palabras que empiezan por la letra elegida.
    """
    def inicial(palabra):
        return palabra[0]  == letra  
    resultado = filter(inicial, lista)
    return list(resultado)

print(iniciales(["casa", "barco", "coche", "moto"], "c"))

""" 15. Crea una función lambda que sume 3 a cada número de una lista dada."""

def suma_3(lista_num):
    """Función que suma 3 a los numeros de una lista

    Args:
        lista_num (list): lista de numeros a los que sumar 3

    Returns:
        list: lista de numeros después de sumarles 3
    """
    numero_mas_3 = lambda x : x + 3 
    resultado = map(numero_mas_3, lista_num)
    return list(resultado)

print(suma_3([12,56,32,0,98]))

""" 16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter()."""

def palabras_largas(cadena, num):
    """Función para retornar palabras más largas que el numero elegido

    Args:
        cadena (str): cadena de texto 
        num (int): numero elegido

    Returns:
        list: lista con las palabras de mas longitud que el numero.
    """
    palabras = cadena.split()
    def mas_largo(palabra):
        return len(palabra) > num
    resultado = filter(mas_largo, palabras)
    return list(resultado)

print(palabras_largas("El Power Metal no gana como Siempre!", 4 ))

""" 17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce()."""

from functools import reduce

def numbers (lista_numeros):
    def combinar (acum, num):
        """Función para unir una lista de digitos en un numero con todos esos digitos

        Args:
            acum (int): numero acumulado 
            num (int): siguiente numero en añadirse

        Returns:
            int: numero uniendo todos los digitos
        """
        return acum * 10 + num
    return reduce(combinar, lista_numeros)

print(numbers([3,5,2,1,5]))

""" 18. Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90."""

def estudiantes_excelentes (estudiantes):
    def excelente (estudiante):
        """Función para seleccionar a los estudiantes con una nota de 90 o más

        Args:
            estudiante (list): lista de diccionarios en los que comprobaremos la nota

        Returns:
            list: lista de los estudiantes con nota mayor o igual a 90
        """
        return estudiante["calificacion"] >=90
    resultado = filter(excelente, estudiantes)
    return list(resultado)

lista_estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 88},
    {"nombre": "Javi", "edad": 33, "calificacion": 99}
]
print(estudiantes_excelentes(lista_estudiantes))

""" 19. Crea una función lambda que filtre los números impares de una lista dada."""

def impar(lista_num):
    """Función para extraer los numeros impares de una lista

    Args:
        lista_num (list): lista de numeros de la que extraer los negativos

    Returns:
        list: lista de numeros impares filtrados
    """
    resultado = filter(lambda x: x % 2 != 0, lista_num)
    return list(resultado)

print(impar([3,34,5,12,1,8,0]))

""" 20. Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter()."""

def solo_numeros(lista_int_str):
    """Función que filtra una lista para entregar solo int

    Args:
        lista_int_str (list): lista de elementos str e int

    Returns:
        list: lista de numeros de la lista inicial
    """
    resultado = filter(lambda x: type(x) == int, lista_int_str)
    return list(resultado)

print(solo_numeros(["casa", 2, "a", 3, 6]))

""" 21. Crea una función que calcule el cubo de un número dado mediante una función lambda."""

def cubo_num(num):
    """Función para calcular el cubo de un numero

    Args:
        num (float): numero al que aplicarle el cubo

    Returns:
        float: resultado de la operación
    """
    resultado = (lambda x: x **3 )(num)
    return resultado

print(cubo_num(3))

""" 22. Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce()."""

def producto_total(lista_num):
    """Función que multiplica todos los numeros de una lista entre si
    """
    def multiplicar(total, num):
        """

        Args:
            total (float): acumulador de las operaciones
            num (float): siguiente numero que multiplicar

        Returns:
            float: resultado de la multiplicación
        """
        return total * num
    return reduce(multiplicar, lista_num)

print(producto_total([2, 10, 7]))

""" 23. Concatena una lista de palabras. Usa la función reduce()."""

def concatenar(lista_palabras):
    """Función para concatenar strings

    Args:
        lista_palabras (list): lista de strings que unir

    Returns:
        str: string de strings unidos
    """
    return reduce(lambda x, y: x + y, lista_palabras)

print(concatenar(["Con", "Katas", "y", "sin", "cerveza", "Javi", "pierde", "la", "cabeza"]))

""" 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce()."""

def diferencia_total(lista_num):
    def resta(total, num):
        """Función para restar los numeros de una lista entre ellos

        Args:
            total (float): total de los numeros restados
            num (float): siguiente numero a restar

        Returns:
            float: total de las restas
        """
      
        return total - num
    return reduce(resta, lista_num)

print(diferencia_total([50, 30, 7]))

""" 25. Crea una función que cuente el número de caracteres en una cadena de texto dada."""

def conteo(caracteres):
    """Función para contar la longitud de una cadena de caracteres

    Args:
        caracteres (str): cadena de caracteres que contar

    Returns:
        int: total de caracteres
    """
    return len(caracteres)

print(conteo("hola mundo"))

""" 26. Crea una función lambda que calcule el resto de la división entre dos números dados."""

resto = lambda num1, num2: num1 % num2
# Función anónima que calcula el resto entre 2 numeros
print(resto(5, 3))

""" 27. Crea una función que calcule el promedio de una lista de números."""

def promedio(lista_num):
    """Función para calcular el promedio de una lista de numeros

    Args:
        lista_num (list): lista de numeros de los que sacar el promedio

    Returns:
        float: resultado de la suma de todos los números dividido entre su longitud.
    """
    return sum(lista_num) / len(lista_num)

print(promedio([2, 5, 8 ,10]))

""" 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada."""

def primer_duplicado(elementos):
    """Función para encontrar el primer duplicado

    Args:
        elementos (float or str): lista de elementos que comparar

    Returns:
        float or str: enseña la primera coincidencia o por consola avisa de que no hay duplicados
    """
    no_duplicado = set()
    for elemento in elementos:
        if elemento in no_duplicado:
            return elemento
        else:
            no_duplicado.add(elemento)
    return print("En tu lista no hay duplicados")

print(primer_duplicado([3, 5, 2, 5, 7]))

""" 29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro."""

def enmascarar(caracteres):
    """Función para ocultar una serie de caracteres menos los últimos 4

    Args:
        caracteres (str or int): caracteres a enmascarar

    Returns:
        str: resultado de enmascarar todo menos los últimos 4 caracteres usando slicing
    """
    texto = str(caracteres)
    enmascarada = "#" * len(texto[:-4]) + texto[-4:]     

    return enmascarada

print(enmascarar(2137147149023))

""" 30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden."""

def anagrama(palabra1, palabra2):
    """Función que comprueba si dos palabras son anagramas, pasando las dos a minusculas, ordenando alfabeticamente y comparando cada letra para saber si son las mismas.

    Args:
        palabra1 (str): primera palabra a comparar
        palabra2 (str): segunda palabra para comparar
    """
    primera = palabra1.lower()
    segunda = palabra2.lower()
    primera_ordenada = sorted(primera)
    segunda_ordenada = sorted(segunda)

    if primera_ordenada == segunda_ordenada:
        print("Las palabras son un anagrama!")
    else:
        print("Las palabras no son un anagrama")

print(anagrama("Roma", "amor"))

""" 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción."""

def buscador():
    """Función para buscar un string dentro de una lista, ambos introducidos por un input del usuario. Se utiliza .strip() para eliminar posibles espacios entre nombres y .split() para separar los nombres introducidos en una lista

    Raises:
        ValueError: Si no encuentra el nombre en la lista lanza un error.
    """
    lista = [nombre.strip()for nombre in input("Ingresa una lista de nombres: ").split(",")]
    nombre = input("Introduce el nombre a buscar: ")
    if nombre in lista:
        print(f"{nombre} encontrado en la lista")
    
    else:
        raise ValueError(f"{nombre} no se encontró en la lista")

buscador()

""" 32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí."""

def buscador_empleado(nombre, lista_empleados):
    """Función para buscar un trabajador en una lista de diccionarios donde hay una serie de empleados y sus puestos.

    Args:
        nombre (str): nombre a buscar en la lista
        lista_empleados (list): lista de diccionarios con nombres de empleados y sus puestos

    Returns:
        str: despues de buscar el nombre en la lista sacamos un str con el puesto del empleado. Si no está en la lista sacamos el nombre diciendo qque no trabaja aquí.
    """
    for empleado in lista_empleados:
        if empleado["nombre"] == nombre:
            return f"Su puesto es {empleado['puesto']}"
    return f"{nombre} no trabaja aquí"
    
empleados = [
    {"nombre": "Ana Pérez", "puesto": "Gerente"},
    {"nombre": "Juan Ruiz", "puesto": "Contable"},
    {"nombre": "María López", "puesto": "Desarrolladora"},
    {"nombre": "Carlos Gómez", "puesto": "Diseñador"},
    {"nombre": "Lucía Fernández", "puesto": "Marketing"}
]

print(buscador_empleado("María López", empleados))


"""33. Crea una función lambda que sume elementos correspondientes de dos listas dadas."""

def suma_listas(lista1, lista2):
    """Función para sumar elementos de dos listas distintas

    Args:
        lista1 (list): primera lista
        lista2 (list): segunda lista

    Returns:
        list: lista resultante de sumar ambas listas
    """
    return list(map(lambda x, y: x + y, lista1, lista2))

print(suma_listas([1, 2, 3], [1, 2, 3]))

"""34. Crea la clase Arbol

    Define un árbol genérico con un tronco y ramas como atributos.
    Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
    Código a seguir:

        - Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
        - Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
        - Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
        - Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
        - Implementar el método quitar_rama para eliminar una rama en una posición específica.
        - Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes."""

class Arbol:
    """Clase que representa un arbol con longitud de su tronco y numero de ramas
    """
    def __init__(self):
        self.longitud_tronco = 1
        self.ramas = []
    
    def crecer_tronco(self):
        """Aumenta la longitud del tronco en 1
        """
        self.longitud_tronco += 1
       
    def nueva_rama(self):
        """Añade una nueva rama a la lista
        """
        self.ramas.append(1)
        
    def crecer_ramas(self):
        """Hace crecer todas las ramas en 1
        """
        self.ramas = [rama +1 for rama in self.ramas]
        
    def quitar_rama(self, posicion):
        """Elimina una rama en una posición especifica

        Args:
            posicion (int): indice de la rama a eliminar
        """
        self.ramas.pop(posicion)
        
    def info_arbol(self):
        """Devuelve la inofrmación del arbol.

        Returns:
            str: Longitud del tronco, numero de ramas y sus longitudes
        """
        return (f"La longitud del tronco es: {self.longitud_tronco}, Su número de ramas es: {len(self.ramas)}, y sus longitudes: {self.ramas}")
    
#Casos de uso: 
    
# a. Crear un árbol.
barbol = Arbol()
# b. Hacer crecer el tronco una unidad.
barbol.crecer_tronco()
# c. Añadir una nueva rama.
barbol.nueva_rama()
# d. Hacer crecer todas las ramas una unidad.
barbol.crecer_ramas()
# e. Añadir dos nuevas ramas.
barbol.nueva_rama()
barbol.nueva_rama()
# f. Retirar la rama situada en la posición 2.
barbol.quitar_rama(1)
# g. Obtener información sobre el árbol.
print(barbol.info_arbol())

""" 35.    Crea la clase UsuarioBanco

        Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
        Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
        Código a seguir:

            - Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
            - Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
            - Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
            - Implementar agregar_dinero para aumentar el saldo del usuario."""

class UsuarioBanco:
    """Creamos la clase UsuarioBanco que tendrá el nombre del usuario, su saldo y si tiene cuenta bancaria.
    """
    def __init__(self, nombre, saldo, cuenta):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta
    
    def retirar_dinero(self, num):
        """Función para retirar dinero de la cuenta.

        Args:
            num (float): cantidad de dinero a retirar

        Raises:
            ValueError: Si el saldo es inferior al num salta error.
        """
        if self.saldo >= num:
            self.saldo -= num
        else:
            raise ValueError("No hay saldo suficiente")
    
    def transferir_dinero(self, num, usuario):
        """Función que transfiere dinero de un usuario a otro

        Args:
            num (float): cantidad a transferir
            usuario (class): usuario que recibe la transferencia

        Raises:
            ValueError: Si el saldo es inferior al num salta error
        """
        if self.saldo >= num:
             self.saldo -= num 
             usuario.saldo += num
        else:
             raise ValueError ("No hay saldo suficiente para la transferencia")

    def agregar_dinero(self, num):
        """Función apara ingresar dinero

        Args:
            num (float): numero a sumar al saldo
        """
        self.saldo += num

# a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.

alicia = UsuarioBanco("Alicia", 100, True)

bob = UsuarioBanco("Bob", 50, True)

# b. Agregar 20 unidades al saldo de Bob.

bob.agregar_dinero(20)
print(f"Saldo de Bob: {bob.saldo}€")

# c. Transferir 80 unidades de Bob a Alicia.

try:
    bob.transferir_dinero(80, alicia)
except ValueError as error:
    print(f"Error al transferir dinero: {error}")
# Meto un try para no parar el codigo y seguir con las katas.

# d. Retirar 50 unidades del saldo de Alicia.

alicia.retirar_dinero(50)
print(f"Saldo de Alicia {alicia.saldo}€")


        

""" 36. Crea una función llamada procesar_texto

        Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
        Código a seguir:

            - Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario.
            - Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado.
            - Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella.
            - Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida.

        Caso de uso:
            Verificar el funcionamiento completo de procesar_texto."""

def contar_palabras(texto):
    """Función para contar palabras de una cadena de texto

    Args:
        texto (str): cadena de texto sobre la que contar cada palabra

    Returns:
        dict: diccionario donde aparece cada palabra y el numero de veces que aparece.
    """
    diccionario_palabras = {}
    lista_palabras = (texto.split())
    for palabra in lista_palabras:
        if palabra in diccionario_palabras:
            # Si la palabra esta en el diccionario le suma 1 a su acumulador
            diccionario_palabras[palabra] +=1
        else:
            diccionario_palabras[palabra] = 1
            # Si no esta en el diccionario la añade y suma 1
    return diccionario_palabras
    
def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    """Funcion que reemplaza una palabra por otra.

    Args:
        texto (str): Cadena de texto que modificar
        palabra_original (str): palabra que va a ser sustituida
        palabra_nueva (str): palabra que sustituye a la original

    Returns:
        str: Cadena de texto despues de reemplazar las palabras original por nueva
    """
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    """Función para eliminar una palabra de una cadena de texto

    Args:
        texto (str): cadena de texto a la que eliminar una palabra
        palabra (str): palabra que va a ser eliminada

    Returns:
        str: Cadena de texto ya modificada
    """
    texto_modificado = texto.replace(palabra, "")
    #Se reemplaza la palabra seleccionada por un espacio
    texto_modificado = " ".join(texto_modificado.split())
    #Evitamos que hayan dobles espacios si la palabra no está en los extremos de la cadena de texto
    return texto_modificado

def procesar_texto(texto, opcion, *args):
    """Función que agrupa las 3 anteriores 

    Args:
        texto (str): texto que va a ser modificado
        opcion (str): opción elegida entre las 3 disponibles

    Returns:
        str: cadena de texto modificada
    """
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion =="eliminar":
        return eliminar_palabra(texto, args[0])

print(procesar_texto("pablito clavó un clavito , qué clavito clavó pablito", "contar"))
print(procesar_texto("El metal es el peor genero!", "reemplazar", "peor", "mejor"))
print(procesar_texto("No se me ocurre nada gracioso", "eliminar", "gracioso"))

""" 37. Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario."""

def ciclo_diario():
    """Función para saber en que periodo del día se esta en base a la hora proporcionada por el usuario.
        Compara las horas para saber en que periodo se encuentra, si la hora es invalida avisa al usuario,

    Returns:
        str: Frase con la hora y el periodo del día
    """
    hora_str = input("Que hora es? ")
    hora = int(hora_str[:2])
    if 0 <= hora <= 6:
        periodo = "noche"
    elif 7<= hora <= 12:
        periodo = "día"
    elif 13 <= hora <= 20:
        periodo = "tarde"
    elif 21 <= hora <= 23:
        periodo = "noche"
    else:
        periodo = "hora inválida"
    return print(f"Son las {hora_str}, es de {periodo}")

ciclo_diario()


""" 38. Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.

        Reglas:
                0 - 69: insuficiente
                70 - 79: bien
                80 - 89: muy bien
                90 - 100: excelente"""

def calificacion_alumno():
    """Funcion para saber la calificacion del alumno en base a su nota. Se usa if y elif para comprar la bnota numerica con su calificación.

    Returns:
        str: Nota y calificación.
    """

    nota = int(input("Cual es tu nota (0-100)? "))
    if 0 <= nota <= 69:
        calificacion = "insuficiente"
    elif 70<= nota <= 79:
        calificacion = "bien"
    elif 80 <= nota <= 89:
        calificacion = "muy bien"
    elif 90 <= nota <= 100:
        calificacion = "excelente"
    else:
        calificacion = "La nota debe estar entre 0 y 100"
    return print(f"Tu nota es {nota}, es un {calificacion}")

calificacion_alumno()

""" 39. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura)."""

import math

def calcular_area(figura, datos):
    """Función para calcular el area de tres figuras geometricas indicando la figura y los datos que tenemos de ellas

    Args:
        figura (str): figura de la que queremos saber el area
        datos (tuple): tupla de datos de la figura

    Returns:
        int or str: Devuelve el area de la figura, si la figura o los datos dan problemas salta un aviso de que algo falla.
    """
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        return math.pi * datos[0] **2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        return "Figura o datos incorrectos!!"
    
print(calcular_area("rectangulo", (5, 2)))

""" 40. Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
    a. Solicitar al usuario el precio original de un artículo.
    b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
    c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
    d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
    e. Mostrar el precio final de la compra, considerando o no el descuento.
    f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones."""

def precio_final():
    """Función para saber el precio final de un producto aplicando el descuento (si procede) del cliente.

    Raises:
        ValueError: Error si el descuento es 0 o negativo

    Returns:
        float: precio final del producto
    """
    precio = float(input("Introduce el precio del producto: "))
    descuento = input("Tienes un cupón de descuento?(si o no?) " ).lower()
    if descuento == "si":
        valor = float(input("Introduce el valor del descuento: "))
        if valor <= 0:
            raise ValueError ("El descuento no puede ser 0 ó negativo")
        else:
            precio_total = precio - valor
            return print(f"El precio final es de: {precio_total} €")
    elif descuento == "no":
        return print(f"El precio es: {precio}€")
    else:
        return print("Solo puedes contestar si o no a la opción de si tienes un cupón")
precio_final()