def merge_sort(arr):
    # Хэрэв 1 элемент байвал буцаа (эрэмбэлэх шаардлаггүй)
    if len(arr) <= 1:
        return arr
    
    # 1. ХУВААХ: Дундаас нь хуваа
    dund = len(arr) // 2
    zuun = arr[:dund]      # Зүүн хэсэг
    baruun = arr[dund:]    # Баруун хэсэг
    
    print(f"Хуваав: {arr} -> {zuun} ба {baruun}")
    
    # 2. РЕКУРС: Хоёр хэсгийг дахин эрэмбэл
    zuun = merge_sort(zuun)
    baruun = merge_sort(baruun)
    
    # 3. НЭГТГЭХ: Эрэмбэлсэн хэсгүүдийг нэгтгэ
    result = []
    i = j = 0
    
    # Хоёр жагсаалтыг харьцуулж нэгтгэх
    while i < len(zuun) and j < len(baruun):
        if zuun[i] < baruun[j]:
            result.append(zuun[i])
            i += 1
        else:
            result.append(baruun[j])
            j += 1
    
    # Үлдсэн элементүүдийг нэм
    result.extend(zuun[i:])
    result.extend(baruun[j:])
    
    print(f"Нэгтгэв: {zuun} + {baruun} = {result}")
    return result


# ТУРШИЛТ
print("=" * 50)
print("MERGE SORT - Энгийн жишээ")
print("=" * 50)

too = [5, 2, 8, 1, 9]
print(f"\nЭхний жагсаалт: {too}\n")

erembe = merge_sort(too)

print(f"\nЭцсийн хариу: {erembe}")
print("=" * 50)

# Өөр жишээ
print("\n\nӨӨР ЖИШЭЭ:")
print("=" * 50)
too2 = [64, 34, 25, 12, 22, 11, 90]
print(f"Эхний жагсаалт: {too2}\n")
erembe2 = merge_sort(too2)
print(f"\nЭцсийн хариу: {erembe2}")