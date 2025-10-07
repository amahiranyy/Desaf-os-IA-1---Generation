# Escribir un programa que elimine los elementos duplicados de un array, asegurando que solo queden elementos únicos.
array = [1, 2, 3, 1, 4, 5, 6, 7, 7, 7, 1, 8, 0.5]
print("\nArray completo: ", array)
correccion = list(dict.fromkeys(array)) # Usando dict.fromkeys() (conserva el orden de forma concisa)
print("El array sin duplicados: ", correccion)

# Escribir un programa que verifique si una cadena o número se lee igual hacia adelante que hacia atrás.
print("\nVerifica si un texto es palindromo")
texto = input("Ingresa el texto: ")
invertido = texto[::-1] # [::-1] significa: recorre el string desde el final hasta el inicio.
if texto == invertido:
    print(texto + " si es un palindromo")
else:
    print(texto + " NO es un palindromo")

# Escribe un programa que encuentre el valor máximo o mínimo en un array sin utilizar funciones integradas como max() o min().
mayor = 1
menor = 1
for recorrido in array:
    if recorrido>mayor:
        mayor=recorrido
    elif recorrido<menor:
        menor=recorrido
print("\nAl evaluar este array: ", array)
print("Se ha determinado que el número menor es " , menor , " y el número mayor es " , mayor)

# Escribe un programa que determine la longitud de una cadena sin utilizar la función integrada len().
cadena = input("\nIngresa una cadena de texto para calcular su longitud: ")
longitud = 0
for letra in cadena:
    longitud=longitud+1
print(cadena + " tiene " , longitud , " caracteres \n")