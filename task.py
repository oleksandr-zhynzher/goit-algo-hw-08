import heapq


def min_cost_to_connect_cables(cable_lengths):
    if not cable_lengths:
        return 0
    
    if len(cable_lengths) == 1:
        return 0
    
    # Створюємо мінімальну купу з довжин кабелів
    heap = cable_lengths.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    
    # Поки в купі більше одного кабелю
    while len(heap) > 1:
        # Витягуємо два найменших кабелі
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        # Витрати на об'єднання цих двох кабелів
        cost = first + second
        total_cost += cost
        
        # Додаємо об'єднаний кабель назад у купу
        heapq.heappush(heap, cost)
    
    return total_cost


cables1 = [4, 3, 2, 6]
result1 = min_cost_to_connect_cables(cables1)
print(f"Кабелі {cables1}: мінімальні витрати = {result1}")

cables2 = [1, 2, 3, 4, 5]
result2 = min_cost_to_connect_cables(cables2)
print(f"Кабелі {cables2}: мінімальні витрати = {result2}")

cables3 = [10]
result3 = min_cost_to_connect_cables(cables3)
print(f"Кабелі {cables3}: мінімальні витрати = {result3}")

cables4 = [5, 3]
result4 = min_cost_to_connect_cables(cables4)
print(f"Кабелі {cables4}: мінімальні витрати = {result4}")

