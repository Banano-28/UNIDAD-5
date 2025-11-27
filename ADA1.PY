def bubble_sort_con_pasos(arr):
    """
    Bubble Sort que cuenta comparaciones e intercambios
    """
    lista = arr.copy()
    n = len(lista)
    comparaciones = 0
    intercambios = 0
    pasadas = 0
    
    print("BUBBLE SORT - CONTEO DE PASOS")
    print(f"Lista original: {lista}")
    print("-" * 50)
    
    for i in range(n):
        pasadas += 1
        intercambio_realizado = False
        print(f"Pasada {i + 1}:")
        
        for j in range(0, n - i - 1):
            comparaciones += 1
            print(f"  Comparación {comparaciones}: {lista[j]} > {lista[j + 1]}", end="")
            
            if lista[j] > lista[j + 1]:
                # Intercambiar elementos
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambios += 1
                intercambio_realizado = True
                print(f" ✓ INTERCAMBIO {intercambios} → {lista}")
            else:
                print(f" ✗ NO intercambia")
        
        if not intercambio_realizado:
            print("  Lista ordenada, terminando temprano")
            break
        print(f"  Estado actual: {lista}")
    
    print("-" * 50)
    print(f"RESULTADO FINAL: {lista}")
    print(f"TOTAL - Pasadas: {pasadas}, Comparaciones: {comparaciones}, Intercambios: {intercambios}")
    return lista, comparaciones, intercambios, pasadas

def selection_sort_con_pasos(arr):
    """
    Selection Sort que cuenta comparaciones e intercambios
    """
    lista = arr.copy()
    n = len(lista)
    comparaciones = 0
    intercambios = 0
    pasadas = 0
    
    print("\nSELECTION SORT - CONTEO DE PASOS")
    print(f"Lista original: {lista}")
    print("-" * 50)
    
    for i in range(n):
        pasadas += 1
        min_idx = i
        print(f"Pasada {i + 1}: Buscando mínimo desde posición {i}")
        
        for j in range(i + 1, n):
            comparaciones += 1
            print(f"  Comparación {comparaciones}: {lista[j]} < {lista[min_idx]}", end="")
            
            if lista[j] < lista[min_idx]:
                min_idx = j
                print(f" ✓ Nuevo mínimo: {lista[min_idx]} en posición {min_idx}")
            else:
                print(f" ✗ No es menor")
        
        if min_idx != i:
            intercambios += 1
            print(f"  INTERCAMBIO {intercambios}: {lista[i]} ↔ {lista[min_idx]}")
            lista[i], lista[min_idx] = lista[min_idx], lista[i]
        
        print(f"  Estado actual: {lista}")
    
    print("-" * 50)
    print(f"RESULTADO FINAL: {lista}")
    print(f"TOTAL - Pasadas: {pasadas}, Comparaciones: {comparaciones}, Intercambios: {intercambios}")
    return lista, comparaciones, intercambios, pasadas

def insertion_sort_con_pasos(arr):
    """
    Insertion Sort que cuenta comparaciones y desplazamientos
    """
    lista = arr.copy()
    n = len(lista)
    comparaciones = 0
    desplazamientos = 0
    inserciones = 0
    
    print("\nINSERTION SORT - CONTEO DE PASOS")
    print(f"Lista original: {lista}")
    print("-" * 50)
    
    for i in range(1, n):
        inserciones += 1
        key = lista[i]
        j = i - 1
        print(f"Inserción {inserciones}: Insertar {key} en posición correcta")
        
        # Mover elementos mayores que key
        while j >= 0:
            comparaciones += 1
            print(f"  Comparación {comparaciones}: {key} < {lista[j]}", end="")
            
            if key < lista[j]:
                desplazamientos += 1
                lista[j + 1] = lista[j]
                j -= 1
                print(f" ✓ Desplazar {lista[j + 2]} → posición {j + 2}")
            else:
                print(f" ✗ Detener")
                break
        else:
            # Si salió del while porque j < 0
            comparaciones += 1
            print(f"  Comparación {comparaciones}: Llegó al inicio")
        
        # Insertar key en posición correcta
        lista[j + 1] = key
        print(f"  Insertar {key} en posición {j + 1}")
        print(f"  Estado actual: {lista}")
    
    print("-" * 50)
    print(f"RESULTADO FINAL: {lista}")
    print(f"TOTAL - Inserciones: {inserciones}, Comparaciones: {comparaciones}, Desplazamientos: {desplazamientos}")
    return lista, comparaciones, desplazamientos, inserciones

def comparar_algoritmos():
    """
    Función principal que ejecuta y compara los tres algoritmos
    """
    numeros = [45, 17, 23, 67, 21, 12, 40, 7]
    
    print("=" * 60)
    print("COMPARACIÓN DE ALGORITMOS DE ORDENAMIENTO")
    print("=" * 60)
    print(f"Lista a ordenar: {numeros}")
    print("=" * 60)
    
    # Ejecutar Bubble Sort
    resultado_bubble, comp_bubble, interc_bubble, pasadas_bubble = bubble_sort_con_pasos(numeros)
    
    # Ejecutar Selection Sort
    resultado_sel, comp_sel, interc_sel, pasadas_sel = selection_sort_con_pasos(numeros)
    
    # Ejecutar Insertion Sort
    resultado_ins, comp_ins, despl_ins, ins_ins = insertion_sort_con_pasos(numeros)
    
    # Resumen comparativo
    print("\n" + "=" * 80)
    print("RESUMEN COMPARATIVO DE EFICIENCIA")
    print("=" * 80)
    print(f"{'ALGORITMO':<20} {'COMPARACIONES':<15} {'INTERCAMBIO/DESPLAZ.':<20} {'PASADAS/INSERCIONES':<20}")
    print("-" * 80)
    print(f"{'Bubble Sort':<20} {comp_bubble:<15} {interc_bubble:<20} {pasadas_bubble:<20}")
    print(f"{'Selection Sort':<20} {comp_sel:<15} {interc_sel:<20} {pasadas_sel:<20}")
    print(f"{'Insertion Sort':<20} {comp_ins:<15} {despl_ins:<20} {ins_ins:<20}")
    print("=" * 80)
    
    # Verificar que todos dan el mismo resultado
    print(f"\n¿Todos los algoritmos dan el mismo resultado? {resultado_bubble == resultado_sel == resultado_ins}")
    print(f"Resultado final ordenado: {resultado_bubble}")

# Ejecutar la comparación
if __name__ == "__main__":
    comparar_algoritmos()

    import random
import time
from functools import partial

def algoritmos_ultra_rapidos():
    """
    Versión ultra optimizada para máxima velocidad con 1000 elementos
    """
    print("VERSIÓN ULTRA RÁPIDA - 1000 ELEMENTOS")
    print("=" * 70)
    
    # Generar 1000 números
    numeros = [random.randint(1, 1000) for _ in range(1000)]
    
    # Bubble Sort ultra rápido
    def bubble_ultra(arr):
        lista, comp, interc = arr.copy(), 0, 0
        n = len(lista)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                comp += 1
                if lista[j] > lista[j + 1]:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]
                    interc += 1
                    swapped = True
            if not swapped:
                break
        return lista, comp, interc
    
    # Selection Sort ultra rápido
    def selection_ultra(arr):
        lista, comp, interc = arr.copy(), 0, 0
        n = len(lista)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                comp += 1
                if lista[j] < lista[min_idx]:
                    min_idx = j
            if min_idx != i:
                lista[i], lista[min_idx] = lista[min_idx], lista[i]
                interc += 1
        return lista, comp, interc
    
    # Insertion Sort ultra rápido
    def insertion_ultra(arr):
        lista, comp, despl = arr.copy(), 0, 0
        for i in range(1, len(lista)):
            key, j = lista[i], i - 1
            while j >= 0:
                comp += 1
                if key < lista[j]:
                    lista[j + 1] = lista[j]
                    despl += 1
                    j -= 1
                else:
                    break
            lista[j + 1] = key
        return lista, comp, despl
    
    # Ejecutar y medir tiempos
    print("Ejecutando algoritmos...")
    
    inicio = time.time()
    res_b, comp_b, interc_b = bubble_ultra(numeros)
    tiempo_b = time.time() - inicio
    
    inicio = time.time()
    res_s, comp_s, interc_s = selection_ultra(numeros)
    tiempo_s = time.time() - inicio
    
    inicio = time.time()
    res_i, comp_i, despl_i = insertion_ultra(numeros)
    tiempo_i = time.time() - inicio
    
    # Mostrar resultados
    print(f"\n{'ALGORITMO':<15} {'TIEMPO':<10} {'COMPARACIONES':<15} {'INTERCAMBIO/DESPLAZ.':<20}")
    print("-" * 65)
    print(f"{'Bubble':<15} {tiempo_b:<10.4f} {comp_b:<15} {interc_b:<20}")
    print(f"{'Selection':<15} {tiempo_s:<10.4f} {comp_s:<15} {interc_s:<20}")
    print(f"{'Insertion':<15} {tiempo_i:<10.4f} {comp_i:<15} {despl_i:<20}")
    print(f"\n¿Resultados iguales? {res_b == res_s == res_i}")

# Ejecutar versión ultra rápida
if __name__ == "__main__":
    algoritmos_ultra_rapidos()