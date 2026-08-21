import math

     # Завдання №1 
     # Знайти периметр та площу прямокутника             

def task1(): 
        print("-" * 20, "Завдання №1", "-" * 20)
        while True:      
                try:
                        a = float(input("Перша сторона прямокутника:")) 
                        b = float(input("Друга сторона прямокутника:"))
                        while a == str or b == str:
                                if a == str:
                                        a = float(input("Помилка, вводіть лише числа"))
                                elif b == str:
                                        b = float(input("Помилка, вводіть лише числа"))
                        while a <= 0 or b <= 0:
                                print("Лише додатні числа")
                                if a <= 0:
                                        a = float(input("Введіть першу сторону повторно: "))
                                elif b <= 0:
                                        b = float(input("Введіть другу сторону повторно: "))
                        area = a * b 
                        print("Площа прямокутника = " + str(area))
                        perimeter = 2 * (a + b)
                        print("Периметр прямокутника = " + str(perimeter))
                        break
                except ValueError:
                        print("Виникла помилка, вводьте лише числа.")

        # Завдання №2 
        # Знайти середнє геометричне 

def task2():
        print("-" * 20, "Завдання №2", "-" * 20)
        while True:
                try:
                        a = float(input("Введіть перше число:"))
                        b = float(input("Введіть друге число:"))
                        while a <= 0 or b <= 0:
                                print("Помилка, вводьте лише додатні числа")
                                if a <= 0:
                                        a = float(input("Введіть ДОДАТНЕ перше число:"))
                                else:
                                        b = float(input("Введіть ДОДАТНЕ друге число:"))
                        c = (a * b)
                        geom_mean = c ** 0.5 # <------- Шукаємо середнє геометричне (geometry mean)#
                        print(geom_mean)
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")

        # Завдання №3 
        # Знайти площу та периметр прямокутника#

def task3():                        
        print("-" * 20, "Завдання №3", "-" * 20)
        while True:
                try:
                        x1 = int(input("x1 ="))
                        y1 = int(input("y1 ="))
                        x2 = int(input("x2 ="))
                        y2 = int(input("y2 ="))
                        width = abs(int(x1 - x2)) # Шукаємо ширину прямокутника#
                        height = abs(int(y1 - y2)) # Шукаємо висоту прямокутника#
                        area = width * height # Шукаємо площу прямокутника#
                        perimeter = 2 * (width + height) # Шукаємо периметр прямокутника#
                        print("Результат: Площа =" + str(area) + ", Периметр = " + str(perimeter))
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")
        # Завдання №4 
        # Перевірити чи парне число#

def task4():                        
        print("-" * 20, "Завдання №4", "-" * 20)
        while True:
                try:
                        a = int(input("Введіть число: "))
                        if a % 2 == 0:
                                print("Число парне")
                        else:
                                print("Число непарне")
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")

        # Завдання 5
        # Перевірити 1) a<b<c 
        # 2)чи хоча б одне з чисел додатне 
        # 3)чи рівно одне з чисел додатне#

def task5():    
        print("-" * 20, "Завдання №5", "-" * 20)
        while True:
                try:
                        a = int(input("Введіть перше число: "))
                        b = int(input("Введіть друге число: "))
                        c = int(input("Введіть третє число: "))
                        nums = [a, b, c]
                        sum = 0
                        if (a < b) and (b < c): # Умова №1 #
                                print("1) True")
                        else:
                                print("1) False")
                        if a > 0 or b > 0 or c > 0: #Хоча б одне з чисел додатне#
                                print("2) Хоча б одне з чисел додатне")
                        else:
                                print("2) Всі числа від'ємні")
                        for i in nums:
                                if i < 0:
                                        i = 0
                                else:
                                        i = 1
                        sum += i
                        if sum == 1:
                                print("3) Рівно одне з чисел додане")
                        else:
                                print("3) Додатніх чисел більше або менше ніж одне")
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")

        # Завдання №6 
        # Перевірити чи поле з координатами біле#

def task6(): 
        print("-" * 20, "Завдання №6", "-" * 20)
        while True:
                try:
                        x = int(input("Координата Х: "))
                        y = int(input("Координата У: "))
                        while not (1 <= x <= 8 and 1 <= y <= 8):
                                print("Координати мають = 1...8!")
                                if 1 < x < 8:
                                        x = int(input("Повторно введіть координату х: "))
                                else:
                                        y = int(input("Повторно введіть координату у"))
                        if (x + y) % 2 == 1:
                                print("Поле з координатами " + str(x) + str(y) + " біле")
                        else:
                                print("Поле з координатами " + str(x) + str(y) + " чорне")
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")

        # Завдання №7
        # Чи може ферзь за один хід перейти з поля х1у1 на поле х2у2 #

def task7(): 
        print("-" * 20, "Завдання №7", "-" * 20)
        while True:
                try:
                        x1 = int(input("Введіть координату №1.1: "))
                        while not (1 <= x1 <= 8):
                                x1 = int(input("Введіть координату №1.1, яка відповідає умові 1 <= x <= 8: "))

                        y1 = int(input("Введіть координату №2.1: "))
                        while not (1 <= y1 <= 8):
                                y1 = int(input("Введіть координату №2.1, яка відповідає умові 1 <= x <= 8: "))

                        x2 = int(input("Введіть координату №1.2: "))
                        while not (1 <= x2 <= 8):
                                x2 = int(input("Введіть координату №1.2, яка відповідає умові 1 <= x <= 8: "))

                        y2 = int(input("Введіть координату №2.2: "))
                        while not (1 <= y2 <= 8):
                                y2 = int(input("Введіть координату №2.2, яка відповідає умові 1 <= x <= 8: "))

                        if x1 == x2 and y1 == y2: # Ферзь ходить як тура (х або у -- рівні) або як слон (|x1-x2| == |y1-y2|)
                                print("Помилка, поля мають відрізнятися")
                                return
                        if x1 == x2 or y1 == y2 or abs(x1-x2) == abs(y1-y2):
                                print("Ферзь  може зробити хід")
                        else:
                                print("Ферзь не може зробити хід")
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")

        # Завдання №8 
        # Вивести у порядку всі цілі числа між А та В включно + кількість натуральних чисел#

def task8():
        print("-" * 20, "Завдання №8", "-" * 20)
        while True:
                try:
                        A = int(input("Введіть число: "))
                        B = int(input("Введіть число, більше за минуле: "))
                        while A > B:
                                print("Помилка")
                                B = int(input("Друге число має бути більше за минуле!: "))
                        list1 = list(range(A, B + 1))
                        print(list1, len(list1))
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")

        # Завдання №9 
        # Число отримане при читанні числа Н справа наліво#

def task9():
        print("-" * 20, "Завдання №9", "-" * 20)
        while True:
                try:
                        N = int(input("Введіть ціле додатне число: "))
                        while N < 0:
                                N = int(input("Введіть ціле ДОДАТНЕ число: "))
                        if N > 0:
                                N = str(N)
                                newN = N[::-1] #за допомогою операції зрізу [::-1] переставляємо наявні у змінній символи задом наперед.
                                #:: Повторно виводить наявні елементи, а -1 виводить їх від останнього символу до першого включно.
                                print(newN)
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")


        # Завдання №10 
        # Відняти 18 від елементів масиву шо більше за середнє значення#

def task10():
        print("-" * 20, "Завдання №10", "-" * 20)
        while True:
                try:
                        masiv = input("Введіть числа через пробіл: ")
                        masiv2 = list(map(int, masiv.split())) #переробляю введені чиселкі у список цілих чисел #
                        mlen = len(masiv2)
                        while mlen <= 1:
                                print(input("Введіть міннімум два числа: "))
                        average = sum(masiv) / len(masiv2)
                        result = []
                        for x in masiv2:
                                if x > average:
                                        result.append(x - 18) #віднімаєм і в кінець списку
                                else:
                                        result.append(x)
                        print("Перероблений масив: ", result)
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")


        # Завдання №11 
        # Вивести тру якщо число просте і фолс єслі нє#

def task11():
        print("-" * 20, "Завдання №11", "-" * 20)
        while True:
                try:
                        a = int(input("Введіть ціле додатнє число, більше за один: "))
                        sum = 0
                        while a <= 1:
                                a = int(input("Введіть ціле додатнє число, більше за один!: "))
                        for i in range(2, int(a ** 0.5 ) + 1):
                                if a % i == 0:
                                        sum = sum + 1
                                else: 
                                        print("FALSE")
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")


        # Завдання №12 
        # Порахувати значення функції#

def task12():
        
        print("-" * 20, "Завдання №12", "-" * 20)
        x = 2
        y = 9
        z = 10.241
        a = ((x ** 2) + 4) / math.sin(z ** 2) + (y / 2)
        print("Значення а = ", a)

        # Завдання №13
        # написати скрипт x3 #

def task13():
        print("-" * 20, "Завдання №13", "-" * 20)
 #Варік номєр раз#
        name = input("Введіть своє ім'я: ")
        surname = input("Введіть своє прізвище: ")
        phone_num = input("Введіть свій номер телефону: ")

        if not name or not surname or not phone_num:
                print("Не залишайте жодні поля порожніми")
        else: 
                print("Спасибі")

#Варік номєр два#
            
        name = input("Введіть своє ім'я: ")
        surname = input("Введіть своє прізвище: ")
        phone_num = input("Введіть свій номер телефону: ")

        if name and surname and phone_num:
                print("Спасибі")
        else:
                print("Не залишайте всі поля порожніми")
        
#Варік номєр трі#
            
        name = input("Введіть своє ім'я: ")
        surname = input("Введіть своє прізвище: ")
        phone_num = input("Введіть свій номер телефону: ")

        if not name or not surname:
                print("Не залишайте поля порожніми")
        else:
                print("Спасибі")

        # Завдання №14
        # 5 спроб користувача, правильний вивід 5 #

def task14():
        print("-" * 20, "Завдання №14", "-" * 20)
        while True:
                try:
                        attempts = 1
                        input1 = int(input("Введіть число: "))
                        while attempts < 5 and input1 != 5:
                                input1 = int(input("Повторіть спробу: "))
                                attempts += 1
                        if input1 == 5:
                                print("Чудовий вибір!")
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")


        # Завдання №15 
        # Вивести числа менше 100 що діляться на 13 без остачі#

def task15():
        print("-" * 20, "Завдання №15", "-" * 20)
        for i in range(1, 101):
                if i % 13 == 0:
                        print(i)
                else:
                        continue

        # Завдання №16 
        # Створити змінну рядкового типу та переконатися, що працювати з символами цього рядка як з ел масиву неможливо
        # Створити другий рядок, об'єднати його з першим, розмножити один з рядків 10 раз за допомогою операції (*)
        # Придумати спосіб вставки в певне місце в рядку символа
        # Як можна створити рядок, що відрізняється від вихідного тільки одним символом 🤯 #

def task16():

        print("-" * 20, "Завдання №16", "-" * 20)

        line = input("Введіть перший рядок: ")
        line2 = input("Введіть другий рядок: ")

# З рядком можна працювати як з масивом для читання але не змінювати!! #

        line_sum = line + line2
        print("Об'єднані рядки: ", line_sum)
        print("Розмножений рядок: ", line * 10)

#Спосіб вставки символа в певне місце в рядку #

        symbol = input("Введіть символ, якиий бажаєте вставити у рядок: ")
        while len(symbol) >= 2:
            symbol = input("Помилка, вводьте лише ОДИН символ: ")

        while True:
                try:
                        insert = int(input("На яку позицію вставляти?: ")) 
                        odz = len(line)
                        while insert < 0 or insert > odz:
                                print("Помилка, вводьте лише числа від 0 до", odz)
                                insert = int(input("Ввести число: "))
                        new_line = line[:insert] + symbol + line[insert:]
                        print("Змінений рядок: ", new_line)
                        break
                except ValueError:
                        print("Виникла помилка, вводіть лише числа!")


#-----------------------------------------------------------------------------------------#

def choice():
        while True:
                try:
                        choice = int(input("Введіть номер завдання (1–16): "))
                        if 1 <= choice <= 16:
                                break
                        else:
                                print("Число має бути в діапазоні від 1 до 16!")
                except ValueError:
                        print("Вводьте лише цілі числа!")
        if choice == 1:
                task1()
        elif choice == 2:
                task2()
        elif choice == 3:
                task3()
        elif choice == 4:
                task4()
        elif choice == 5:
                task5()
        elif choice == 6:
                task6()
        elif choice == 7:
                task7()
        elif choice == 8:
                task8()
        elif choice == 9:
                task9()
        elif choice == 10:
                task10()
        elif choice == 11:
                task11()
        elif choice == 12:
                task12()
        elif choice == 13:
                task13()
        elif choice == 14:
                task14()
        elif choice == 15:
                task15()
        elif choice == 16:
                task16()
while True:
        choice()


