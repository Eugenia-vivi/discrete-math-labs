def run_automaton(input_string):

    # Опис автомата
    # Таблиця переходів: поточний стан - символ - наступний стан
    transitions = {
        'S0': {'a': 'S1', 'b': 'S0'},  # S0: Очікування сировини
        'S1': {'a': 'S1', 'b': 'S0'}   # S1: Виробництво триває
    }
    
    # Початковий стан
    start_state = 'S0'
    
    # Кінцеві стани коли виробництво активне
    final_state = {'S1'}
    
    # Описи станів
    state = {
        'S0': 'Очікування сировини (Виробництво ПРИЗУПИНЕНЕ)',
        'S1': 'Виробництво триває (Виробництво АКТИВНЕ)'
    }
    
    #Ініціалізація
    current_state = start_state
    print("---> Запуск ДСА Виробництва Дверей")
    print(f"Початковий стан: {current_state} ({state[current_state]})\n")
    
    step = 0
    is_valid = True
    
    # Імітація покрокової роботи
    for symbol in input_string:
        step += 1
        print(f"{step}. Зчитування -> Поточний стан: {current_state}")
        print(f"  Символ: '{symbol}'", end=" ")
        
        # Перевірка на допустимість символу
        if symbol not in transitions[current_state]:
            print("\nПОМИЛКА: Недопустимий символ. Перехід неможливий")
            is_valid = False
            break
        
        # Перехід
        next_state = transitions[current_state][symbol]
        print(f"-> Наступний стан: {next_state}")
        print(f"  Опис: {state[next_state]}")
        
        current_state = next_state
    
    # Результат
    print("\n~~~~~~~~~~~~~~~ Зупинка Автомата ~~~~~~~~~~~~~~~")
    print(f"Завершено зчитування ланцюжка: '{input_string}'")
    print(f"Кінцевий стан: {current_state}")

    if not is_valid:
        print("\nРЕЗУЛЬТАТ: Ланцюжок не допускається. Помилка вводу")
    elif current_state in final_state:
        print("\nРезультат: Ланцюжок допускається")
        print("Виробництво успішно завершило цикл і перебуває в АКТИВНОМУ стані (S1).")
    else:
        print("\nРЕЗУЛЬТАТ: Ланцюжок не допускається.")
        print("Виробництво зупинилося і перебуває в стані ОЧІКУВАННЯ (S0).")



# Допустимий ланцюжок - виробництво закінчується активно
print("-" * 40)
print("\nПриклад 1: Ланцюжок 'aba'")
run_automaton("aba")

# 2. Недопустимий ланцюжок - виробництво закінчується зупиненим
print("-" * 40)
print("\nПриклад 2: Ланцюжок 'ab'")
run_automaton("ab")

# Постійне очікування, потім активація
print("-" * 40)
print("\nПриклад 3: Ланцюжок 'bba'")
run_automaton("bba")

# Обробка помилки
print("-" * 40)
print("\nПриклад 4: Ланцюжок 'ab1ba'")
run_automaton("ab1ba")