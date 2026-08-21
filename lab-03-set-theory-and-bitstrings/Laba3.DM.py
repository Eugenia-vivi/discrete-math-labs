# Функція для введення множини з клавіатури
def input_set(prompt):
    # Вводимо елементи множини
    elements = input(prompt).split()
    # Перевірка на порожній ввід
    while len(elements) < 1:
        elements = input("Не залишайте поле порожнім! " + prompt).split()
    # Повертаємо список елементів множини
    return [int(e) for e in elements]

# Операція об’єднання множин (A ∪ B)
def union(A, B):
    result = A.copy()  # Починаємо з копії першої множини
    for elem in B:  # Проходимо по елементах другої множини
        if elem not in result:  # Якщо елемента немає в результаті
            result.append(elem)  # Додаємо елемент
    return result

# Операція перетину множин (A ∩ B)
def intersection(A, B):
    result = []  # Створюємо порожній список для результату
    for elem in A:  # Проходимо по елементах першої множини
        if elem in B:  # Якщо елемент є в другій множині
            result.append(elem)  # Додаємо елемент у результат
    return result

# Операція різниці множин (A - B)
def difference(A, B):
    result = []  # Створюємо порожній список для результату
    for elem in A:  # Проходимо по елементах першої множини
        if elem not in B:  # Якщо елемент відсутній в другій множині
            result.append(elem)  # Додаємо елемент у результат
    return result

# Операція доповнення множини (A^C), тут універсумом вважаємо найбільший елемент з усіх множин
def complement(A, universe):
    return [x for x in universe if x not in A]  # Додаємо всі елементи універсуму, яких немає в A

# Операція симетричної різниці множин (A Δ B)
def symmetric_difference(A, B):
    result = []  # Створюємо порожній список для результату
    for elem in A:  # Проходимо по елементах першої множини
        if elem not in B:  # Якщо елемент не входить в другу множину
            result.append(elem)  # Додаємо елемент у результат
    for elem in B:  # Проходимо по елементах другої множини
        if elem not in A:  # Якщо елемент не входить в першу множину
            result.append(elem)  # Додаємо елемент у результат
    return result

# Операція декартового добутку множин (A × B)
def cartesian_product(A, B):
    result = []  # Створюємо порожній список для результату
    for a in A:  # Проходимо по кожному елементу з A
        for b in B:  # Проходимо по кожному елементу з B
            result.append((a, b))  # Створюємо пару (a, b) та додаємо до результату
    return result

# Перевірка, чи є множина A підмножиною множини B
def is_subset(A, B):
    for elem in A:  # Проходимо по кожному елементу множини A
        if elem not in B:  # Якщо елемент не знайдений у B
            return False  # Тоді A не є підмножиною B
    return True  # Якщо всі елементи з A є в B, то A є підмножиною B

# Перевірка, чи є множини рівними
def are_equal(A, B):
    return sorted(A) == sorted(B)  # Множини рівні, якщо їх елементи однакові в будь-якому порядку

# Представлення множини у вигляді бітового рядка
def to_bitstring(A, max_element):
    bitstring = ['0'] * (max_element + 1)  # Створюємо список з 0, довжина якого max_element + 1
    for elem in A:  # Проходимо по елементах множини
        if elem <= max_element:  # Якщо елемент менший або рівний максимальному елементу
            bitstring[elem] = '1'  # Встановлюємо відповідний біт в 1
    return ''.join(bitstring)  # Повертаємо бітовий рядок

# Перетворення бітового рядка назад у множину
def from_bitstring(bitstring):
    return [i for i, bit in enumerate(bitstring) if bit == '1']  # Повертаємо множину з індексів, де біт = 1

# Операція об’єднання над бітовими рядками
def bitwise_union(bitstring1, bitstring2):
    return ''.join('1' if b1 == '1' or b2 == '1' else '0' for b1, b2 in zip(bitstring1, bitstring2))

# Операція перетину над бітовими рядками
def bitwise_intersection(bitstring1, bitstring2):
    return ''.join('1' if b1 == '1' and b2 == '1' else '0' for b1, b2 in zip(bitstring1, bitstring2))

# Операція різниці над бітовими рядками
def bitwise_difference(bitstring1, bitstring2):
    return ''.join('1' if b1 == '1' and b2 == '0' else '0' for b1, b2 in zip(bitstring1, bitstring2))

# Операція симетричної різниці над бітовими рядками
def bitwise_symmetric_difference(bitstring1, bitstring2):
    return ''.join('1' if b1 != b2 else '0' for b1, b2 in zip(bitstring1, bitstring2))


# Введення множин A та B
A = input_set("Введіть елементи першої множини через пробіл: ")
B = input_set("Введіть елементи другої множини через пробіл: ")

# Визначаємо найбільший елемент для представлення множин у вигляді бітових рядків
max_element = max(max(A), max(B))

# Представлення множин A та B у вигляді бітових рядків
A_bitstring = to_bitstring(A, max_element)
B_bitstring = to_bitstring(B, max_element)

# Виконання операцій над множинами
print(f"Об’єднання множин: {union(A, B)}")
print(f"Перетин множин: {intersection(A, B)}")
print(f"Різниця множин: {difference(A, B)}")
print(f"Доповнення множини A: {complement(A, list(range(max_element+1)))}")
print(f"Симетрична різниця множин: {symmetric_difference(A, B)}")
print(f"Декартовий добуток множин: {cartesian_product(A, B)}")

# Виконання операцій над бітовими рядками
print(f"Об’єднання бітових рядків: {bitwise_union(A_bitstring, B_bitstring)}")
print(f"Перетин бітових рядків: {bitwise_intersection(A_bitstring, B_bitstring)}")
print(f"Різниця бітових рядків: {bitwise_difference(A_bitstring, B_bitstring)}")
print(f"Симетрична різниця бітових рядків: {bitwise_symmetric_difference(A_bitstring, B_bitstring)}")

# Перевірка, чи є A підмножиною B та чи є множини рівними
print(f"Чи є A підмножиною B? {is_subset(A, B)}")
print(f"Чи є множини A і B рівними? {are_equal(A, B)}")
    