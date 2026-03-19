# --- EJERCICIO 3: OPTIMIZACIÓN DE CÓDIGO ---

# 1. ¿Cómo reducir líneas y usar características del lenguaje?
"""
El código original crea una lista vacía, recorre números del 1 al 100 
y usa un 'if' para ver si son pares antes de guardarlos.
En Python, podemos usar algo llamado 'List Comprehension' para hacer 
todo eso de forma directa y elegante.
"""

# --- VERSIÓN OPTIMIZADA (List Comprehension) ---

# Esta línea hace exactamente lo mismo que las 5 líneas del código original:
# "Crea una lista con los números 'i' en el rango del 1 al 101, pero solo si el residuo de i/2 es 0"
pares = [i for i in range(1, 101) if i % 2 == 0]

print(pares)


# --- OTRA OPCIÓN AÚN MÁS RÁPIDA ---
"""
Si queremos ser súper eficientes, podemos pedirle a 'range' que 
salte de 2 en 2 empezando desde el 2. Así ni siquiera necesitamos el 'if'.
"""
pares_v2 = list(range(2, 101, 2))

# print(pares_v2)

# ¿Por qué es mejor así?
"""
- Menos líneas: Pasamos de 5 líneas a solo 1.
- Más rápido: Python procesa las 'List Comprehensions' mucho más rápido 
  que un ciclo 'for' normal con un 'append'.
- Estilo moderno: Es la forma en que los desarrolladores de Python 
  escriben este tipo de lógica actualmente.
"""