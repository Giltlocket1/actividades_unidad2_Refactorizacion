# --- EJERCICIO 2: REFACTORIZACIÓN ---

# 1. ¿Cómo hacerlo más "Pythonico" y mejorar la legibilidad?
"""
En Python, no necesitamos usar un contador o un índice (la 'i') para 
ver lo que hay dentro de una lista. Podemos pedirle a Python que nos 
traiga directamente cada objeto de la lista, uno por uno.
"""

# Código original:
# lista=[10,20,30,40]
# for i in range(len(lista)):
#     print(lista[i])

# --- VERSIÓN REFACTORIZADA ---

# Primero, ponemos espacios para que se vea más limpio
lista = [10, 20, 30, 40]

# En lugar de usar range(len()), recorremos la lista directamente.
# Es mucho más natural, como leer una frase: "Para cada número en la lista, imprímelo".
for numero in lista:
    print(numero)

# ¿Por qué es mejor así?
"""
- Es más fácil de leer: Cualquiera entiende qué hace el código al primer vistazo.
- Menos errores: Al no usar índices [i], no hay riesgo de equivocarse con los números.
- Es más rápido: Python está diseñado para trabajar así con las colecciones de datos.
"""