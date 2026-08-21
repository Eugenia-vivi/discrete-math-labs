import random
from datetime import datetime
import numpy as np  # type: ignore

def validate_list():
    while True:
        user_input = input("Введіть елементи масиву через пробіл (тільки цілі числа): ")
        elements = user_input.split()
        # Перевіряємо, чи всі елементи є цілими числами
        if all(item.isdigit() for item in elements):
            # Перетворюємо елементи на цілі числа
            return [int(item) for item in elements]
        else:
            print("Помилка! Всі елементи повинні бути цілими числами. Введіть дані повторно.")

def validate():
    while True:
        user_input = input("Введіть ціле число: ")
        if user_input.isdigit() and user_input != "":
            return int(user_input)
        else:
            print("Помилка, вводьте лише ціле число!")
            
            
def sort(array):
    x = len(array)
    for i in range(x - 1):
        for j in range(x - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array


def task1():
    #Створіть масив A і заповніть його цілими числами від 0 до 999. Підказка: не
    #варто користуватися циклами. Це неефективно, ліпше використовувати функцію range().
    print("--" * 10 + "Завдання №1" + "--" * 10)
    A = list(range(0, 1000))
    A = np.array(A)
    print(A)

def task2():
    print("--" * 10 + "Завдання №2" + "--" * 10)
    # Напишіть функцію із змінною кількістю аргументів, що є цілими числами, яка
    # повертає масив, що складається із цих цілих чисел
    list1 = validate_list()
    array = np.array(list1)
    print(array)

def task3():
    print("--" * 10 + "Завдання №3" + "--" * 10)
    #Написати дві функції, що приймають масив як аргумент, одна з яких повертає
    #масив, що відсортовано за зростанням, а інша – за спаданням.
    input = validate_list()
    growth = np.array(sort(input))
    decline = np.array(growth[::-1])
    print("Масив відсортований за зростанням: ", growth, "\nМасив відсортований за спаданням: ", decline)

def task4():
    print("--" * 10 + "Завдання №4" + "--" * 10)
    #Два масиви впорядковано за зростанням. Напишіть функцію, що їх зливає в
    #третій масив, також упорядкований за зростанням. Напишіть функцію, що
    #включає в такий же спосіб елементи другого масиву в перший, але не
    #використовуйте третього масиву
    input = validate_list()
    input2 = validate_list()
    A = sort(input)
    B = sort(input2)
    union = np.array(sort(A + B))
    print(union)
    for el in B:
        if el not in A:  # Перевіряємо на відсутність елемента
            A.append(el)
    np.array(A.sort())
    print(A)
    
def task5():
    print("--" * 10 + "Завдання №5" + "--" * 10)
    #Напишіть функцію RandomArray з цілим аргументом N, що повертає масив, який
    #заповнено випадковим чином різними цілими числами від 1 до N. Використати
    #модуль random. Підказка: нагромаджуйте елементи в масиві методом append,
    #перевіряючи наявність в ньому елемента за допомогою методу count.
    result = []
    N = validate()
    while len(result) < N:
        random_el = random.randint(1, N)
        if random_el not in result:
            np.array(result.append(random_el))
    print(result)

def task6():
    print("--" * 10 + "Завдання №6" + "--" * 10)
    #Створіть одномірний масив a, заповнений дійсними числами від 1.0 до 100.0.
    #Перетворіть цей масив у матрицю b розміром
    #10x10.
    a = np.arange(1, 101)
    b = a.reshape(10, 10) #метод для зміни форми масиву. Ця операція дозволяє перетворити одномірний масив на багатовимірний, змінити кількість рядків і стовпців або додати й видалити виміри, зберігаючи при цьому загальну кількість елементів. 
    print(b)

def task7():
    print("--" * 10 + "Завдання №7" + "--" * 10)
    #Подайте матрицю 10x10 як рядок.
    matrix = np.arange(1, 101)
    matrix = matrix.reshape(10, 10)
    matrix_string = matrix.reshape(1, 100)
    print(matrix_string)

def task8():
    print("--" * 10 + "Завдання №8" + "--" * 10)
    #Змініть розмірність масиву a з 1x100 на 100x1 (перетворіть його із вектора-
    #стовпця у вектор-рядок)
    array = np.arange(1, 101)  # Створимо масив розміру 1x100
    array_reshaped = array.reshape(100, 1)  # Змінимо його форму на 100x1
    print(array_reshaped)
    
def task9():
    print("--" * 10 + "Завдання №9" + "--" * 10)
    #Створіть масив вигляду: 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3 1 2 3
    #(10 повторень 1 2 3)
    array = np.resize(np.array([1, 2, 3]), 30)  # Масив із 10 повторень 1, 2, 3
    print(array)
    
def task10():
    print("--" * 10 + "Завдання №10" + "--" * 10)
    #Створіть нульову матрицю 10x10
    zero_matrix = np.zeros((10, 10))  # Нульова матриця 10x10
    print(zero_matrix)

def task11():
    print("--" * 10 + "Завдання №11" + "--" * 10)
    #Сформуйте вектори з найбільших та найменших елементів стовпців, рядків,
    #використовуючи наявні в Numpy функції
    matrix = np.random.randint(0, 100, (10, 10))  # Створюємо випадкову матрицю 10x10
    print("Випадкова матриця:\n", matrix)
    max_in_columns = np.max(matrix, axis=0)  # Максимум по стовпцях axis=0 - операція по стовпцях, 1 - по рядках
    min_in_columns = np.min(matrix, axis=0)  # Мінімум по стовпцях
    max_in_rows = np.max(matrix, axis=1)  # Максимум по рядках
    min_in_rows = np.min(matrix, axis=1)  # Мінімум по рядках

    print("\nВектор найбільших елементів рядків:\n", max_in_rows)
    print("Вектор найменших елементів рядків:\n", min_in_rows)
    print("\nВектор найбільших елементів стовпців:\n", max_in_columns)
    print("Вектор найменших елементів стовпців:\n", min_in_columns)
    
def task12():
    print("--" * 10 + "Завдання №12" + "--" * 10)
    #Підрахувати кількість елементів масиву, які не менші від вказаного числа
    array = np.random.randint(1, 100, (1, 10))  # Створюємо випадковий масив
    N = validate()
    count = np.sum(array >= N)  # Підрахуємо елементи, більші або рівні N
    print("Випадковий масив:\n", array)
    print("Кількість елементів масиву, які більші за ", N,":", count)
    
def task13():
    print("--" * 10 + "Завдання №13" + "--" * 10)
    #Дано два списки зі словами. Напишіть функцію, яка повертає список зі слів, які є
    #тільки в одному з цих списків
    list1 = input("Введіть слова для першого списку (через пробіл): ").split()
    list2 = input("Введіть слова для другого списку (через пробіл): ").split()

    list1 = [word.lower() for word in list1]
    list2 = [word.lower() for word in list2]

    result = []
    # додаємо слова, які є лише в першому списку
    for word in list1:
        if word not in list2 and word not in result:
            result.append(word)
    # додаємо слова, які є лише в другому списку
    for word in list2:
        if word not in list1 and word not in result:
            result.append(word)

    print("Слова, які є лише в одному зі списків: ", result)

def task14():
    print("--" * 10 + "Завдання №14" + "--" * 10)
    #Зі списку з назвами місяців створіть кортеж, елементами якого будуть назви
    #місяців, згруповані в кортежі за порами року
    months = [
        "січень", "лютий", "березень", "квітень", "травень", "червень", "липень", "серпень", "вересень", "жовтень", "листопад", "грудень"]

# створюємо кортеж з групуванням за порами року
    seasons = (
        ((months[11], months[0], months[1])),
        ((months[2], months[3], months[4])),
        ((months[5], months[6], months[7])),
        ((months[8], months[9], months[10]))
    )
    print("Список:\n", months)
    print("Згрупований кортеж:\n", seasons)

def task15():
    print("--" * 10 + "Завдання №15" + "--" * 10)
    """Є кортеж списків такої структури:
    ([ПІБ,ДД.ММ.ГГ],[ПІБ,ДД.ММ.ГГ],[ПІБ,ДД.ММ.ГГ],...,[ПІБ,ДД.ММ.ГГ]), де ПІБ –
    прізвище, ім'я та по-батькові студента, ДД.ММ.ГГ – дата його народження.
    Напишіть функцію, що повертає цей же кортеж, але упорядкований за
    зростанням дат народження. Зверніть увагу, що елементами кортежу тут є
    списки."""
    data = (
    ["Іваненко Іван Дмитрович", "12.03.04"],
    ["Петренко Олена Степанівна", "05.07.01"],
    ["Сидоров Олексій Віталійович", "20.01.03"]
    )
    dates = []
    for item in data:
        date_obj = datetime.strptime(item[1], "%d.%m.%y") # item[1] — рядок дати, перетворюємо на datetime
        dates.append(date_obj)
    sorted_data = sorted(data, key=lambda x: datetime.strptime(x[1], "%d.%m.%y")) # Сортування даних за датою
    for person in sorted_data: #datetime.strptime() — це функція, яка читає рядок у заданому форматі та перетворює його на дату.
        """key — це функція, яка визначає, за чим сортувати.
        lambda x: ... — анонімна функція (вона не має імені).
        x — це кожен елемент з data"""
        print(person)

def task16():
    print("--" * 10 + "Завдання №16" + "--" * 10)
    """16. Напишіть функцію, що обчислює вартість замовлення згідно з прейскурантом
    (який зберігається як кортеж списків): ([ТОВАР,ЦІНА, КІЛ-ТЬ], [ТОВАР,ЦІНА, КІЛ-
    ТЬ],...,[ТОВАР,ЦІНА, КІЛ-ТЬ]) Замовлення так само визначається кортежем:
    ((ТОВАР, КІЛ-ТЬ), (ТОВАР, КІЛ-ТЬ),...,(ТОВАР, КІЛ-ТЬ)) Функція повертає
    від’ємне значення, якщо запитувана кількість товару перевищує наявну його
    кількість (-1), або товару із вказаним найменуванням немає в прейскуранті (-2).
    Якщо запит задоволено, відповідно зменшіть наявну КІЛЬКІСТЬ одиниць
    запитаних товарів у прейскуранті. Передбачте, що дані можуть вводитися і
    зберігатися з використанням великих і малих літер, а також можуть містити
    зайві пробіли ('ХЛІБ', 'хліб', 'хліб ' тощо)."""
    # Прейскурант: (ТОВАР, ЦІНА, КІЛЬКІСТЬ)

    def calculate_order(pricelist, order):
        """
        Обчислює вартість замовлення згідно з прейскурантом.
        Повертає:
        - Вартість замовлення, якщо все доступно
        - -1, якщо замовлена кількість більша за наявну
        - -2, якщо товару немає в прейскуранті
        """

        total_cost = 0  # змінна для накопичення загальної вартості

        for item_name, item_qty in order:
            # Прибираємо пробіли та великі чи малі літери
            normalized_name = item_name.strip().lower()

            found = False  # Чи знайшли товар у прейскуранті

            for product in pricelist:
                name, price, qty = product
                # Редагуєм назву товару у прейскуранті
                if name.strip().lower() == normalized_name:
                    found = True
                    if item_qty > qty:
                        return -1 # Повертаємо -1 якщо запитана кількість більша за наявну
                    total_cost += price * item_qty # Інакше — додаємо до загальної вартості і зменшуємо кількість у прейскуранті
                    product[2] -= item_qty
                    break

            if not found:
                # Якщо товар не знайдено — повертаємо -2
                return -2

        return total_cost

    pricelist = (
        ["Хліб", 20, 10],
        ["Молоко", 35, 5],
        ["Яблуко", 15, 20],
        ["Цукор", 30, 8],
    )

    order_list = []

    print("Введіть замовлення. Для завершення введіть 'stop' ")
    
    while True:
        product_name = input("Введіть назву товару: ").strip()
        if product_name.lower() == "stop":
            break
        
        print("Введіть кількість товару для замовлення")
        qty = validate()
        order_list.append((product_name, qty))

    order = tuple(order_list)

    result = calculate_order(pricelist, order)

    if result == -1:
        print("Недостатньо товарів в наявності (-1)")
    elif result == -2:
        print("Товару немає в наявності (-2)")
    else:
        print("Вартість замовлення: ", result, " грн")

def task17():
    print("--" * 10 + "Завдання №17" + "--" * 10)
    #17. Протестуйте скрипт із описом класу Student (див. Довідкові матеріали). Додайте
    #наступні атрибути до класу Student (phone number, email address, degree тощо).
    class Student:
        """Зберігає особисті дані студента, email, name ..."""
        def __init__(self, name ="John Doe", courses =[], phone ="", email ="" + "", degree =""):
            self.name = name
            self.courses = courses
            self.phone = phone
            self.email = email
            self.degree = degree
            print("Створено об’єкт для "+ name)

        def printDetails(self):
        # Виводить атрибути
            print("Ім’я: ", self.name)
            print("Курси: ", self.courses)
            print("Телефон: ", self.phone)
            print("Email: ", self.email)
            print("Ступінь: ", self.degree)

        def enroll(self, course):
        # Додає навчальні курси
            self.courses.append(course)

    # Створення об'єкту студента з початковими даними
    student1 = Student("Mary", ["L548"], phone="111111111111", email="mary@gmail.com", degree="Бакалавр")

    print("Уведіть курси, які вивчає", student1.name)
    newcourse = input("Уведіть номер курсу або 'stop': ")

    while newcourse.lower() != "stop":
        student1.enroll(newcourse)
        print("Уведіть курси, які вивчає", student1.name)
        newcourse = input("Уведіть номер курсу або 'stop': ")
        if newcourse.lower() == "stop":
            break
    student1.printDetails()

def task18():
    print("--" * 10 + "Завдання №18" + "--" * 10)
    '''Створіть клас Employee, що містить інформацію: name, age (вік), position
    (посада), pay (заробітна плата). Реалізуйте та протестуйте корисні методи
    класу.'''
    class Employee:
        def __init__(self, name, age, position, pay):
            self.name = name
            self.age = age
            self.position = position
            self.pay = pay
            print("Створено об'єкт для "+ name)
        
        def printDetails(self):
            print("Ім'я: ", self.name)
            print("Вік: ", self.age)
            print("Посада: ", self.position)
            print("Заробітна плата: ", self.pay)

        def changePay(self):
            name = self.name
            print("Введіть суму на яку хочете збільшити зп", self.name)
            count = validate()
            old_pay = self.pay
            self.pay += count
            print("Заробітну плату успішно підвищено з", old_pay, " до ", self.pay )

    employee1 = Employee("Вася", 44, "Офісний працівник", 20000)
    employee2 = Employee("Кузя", 50, "Кур'єр", 17000)

    employee1.printDetails()
    employee2.printDetails()
    
    employee1.changePay()
    employee2.changePay()


def tasks():
    while True:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\nВведіть номер завдання (1-18): \n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        task_num = validate()
        while task_num > 18:
            print("Помилка, вводьте лише числа від 1 до 18!")
            task_num = validate()
            
        task_list = [globals()[f"task{i}"] for i in range(1, 19)]
        task_list[task_num - 1]()
        
tasks()
