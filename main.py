# main.py

def suma_pares(numeros):
    # TODO: El alumno debe implementar la lógica aquí
    # Debe retornar la suma de los números pares de la lista
    suma: int = 0
    for numero in numeros:
        if numero %2 == 0:
            suma += numero
    
    return suma

if __name__ == "__main__":
    # 1. Leemos la entrada que inyectará el Autograder de GitHub
    entrada = input()
    
    # 2. Convertimos el texto (ej: "1 2 3 4...") en una lista de enteros
    lista_numeros = [int(x) for x in entrada.split()]
    
    # 3. Llamamos a la función
    resultado = suma_pares(lista_numeros)
    
    # 4. Imprimimos SOLO el resultado final para que el sistema lo evalúe
    print(resultado)
