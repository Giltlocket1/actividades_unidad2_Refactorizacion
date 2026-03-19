# --- EJERCICIO 4: ANÁLISIS DE COMPLEJIDAD ---

# 1. ¿Cuál es su complejidad?
"""
Su complejidad es Cuadrática, representada como O(n²).
Esto pasa porque tienes un ciclo dentro de otro. Si la lista tiene 10 elementos, 
el código hará 10 x 10 = 100 operaciones. Si tiene 1000, hará 1,000,000.
"""

# 2. ¿Por qué puede ser problemático?
"""
El problema es que el tiempo de ejecución crece "muy rápido". 
Si la lista de datos se vuelve muy grande (por ejemplo, millones de registros), 
el programa se va a quedar colgado o tardará horas en terminar 
porque el trabajo se multiplica por sí mismo.
"""

# 3. ¿Cómo podría evitarse en algunos casos?
"""
- Usar Diccionarios o Sets: Si estás buscando algo, estos son mucho más 
  rápidos que recorrer una lista dos veces.
- Divide y vencerás: Usar algoritmos más inteligentes (como Quicksort o Merge Sort) 
  que reducen el trabajo a algo llamado O(n log n).
- Librerías optimizadas: Usar herramientas como 'numpy' que hacen estas 
  operaciones de forma interna y súper veloz.
"""

# Ejemplo 
lista = [1, 2, 3]
print("Ejecutando operaciones...")

for i in lista:
    for j in lista:
        # Aquí se ve cómo por cada elemento, recorremos TODA la lista otra vez
        print(f"Par: ({i}, {j})")

print("Hecho.")