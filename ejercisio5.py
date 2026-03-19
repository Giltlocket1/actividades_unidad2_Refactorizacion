# --- EJERCICIO 5: FUNCIONES Y REUTILIZACIÓN ---

# 1. Definición de las funciones requeridas:
"""
Para cumplir con los requisitos de "código limpio" y "evitar duplicación", 
usamos las herramientas que ya trae Python. Esto hace que las funciones 
sean cortas y fáciles de mantener.
"""

def calcular_promedio(lista):
    # Reutilizamos sum() y len() para no hacer ciclos manuales
    if not lista:
        return 0
    return sum(lista) / len(lista)

def encontrar_maximo(lista):
    # Python ya tiene una función optimizada para esto
    return max(lista) if lista else None

def encontrar_minimo(lista):
    # Al igual que el máximo, usamos la función nativa min()
    return min(lista) if lista else None

# --- PRUEBA DEL PROGRAMA ---

numeros = [5, 10, 15, 20, 25]

# Guardamos los resultados llamando a nuestras funciones
promedio = calcular_promedio(numeros)
valor_max = encontrar_maximo(numeros)
valor_min = encontrar_minimo(numeros)

# Mostramos los resultados de forma clara
print(f"Lista de números: {numeros}")
print(f"Promedio: {promedio}")
print(f"Valor Máximo: {valor_max}")
print(f"Valor Mínimo: {valor_min}")


# --- POR QUÉ ESTO ES "CÓDIGO LIMPIO"? ---
"""
- Funciones reutilizables: Puedes usar 'encontrar_maximo' con cualquier 
  otra lista de números en el futuro.
- Evitar duplicación: No escribimos ciclos 'for' tres veces; dejamos que 
  Python haga el trabajo sucio con sum(), max() y min().
- Legibilidad: El nombre de la función te dice exactamente qué hace sin 
  necesidad de leer toda la lógica interna.
"""

git config --global user.name "Giltlocket1"
git config --global user.email "adriangaliove123@gmail.com"