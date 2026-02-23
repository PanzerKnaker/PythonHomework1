# This is a sample Python script.


# Задание 1
def task1():
    phrase1 = str(input('Введите первую Фразу'))
    phrase2 = str(input('Введите вторую Фразу'))
    if len(phrase1) > len(phrase2):
        print('Фраза 1 длиннее фразы 2')
    elif len(phrase1) < len(phrase2):
        print('Фраза 2 длиннее фразы 1')
    else:
        print('Фразы равной длинны')

# Задание 2
def task2():
    year = int(input('введите год'))
    if year % 4 == 0:
        print('високосный год')
    else:
        print('обычный год')

# Задание 3
def task3():
    day = int(input('введите день'))
    month = str(input('введите месяц'))
    if (day >= 21 and month == 'Март') or (day <= 20 and month == 'Апрель'):
        print('Ваш знак зодиака: Овен')
    elif (day >= 20 and month == 'Апрель') or (day <= 20 and month == 'Май'):
        print('Ваш знак зодиака: Телец')
    elif (day >= 21 and month == 'Май') or (day <= 20 and month == 'Июнь'):
        print('Ваш знак зодиака: Близнецы')
    elif (day >= 21 and month == 'Июнь') or (day <= 22 and month == 'Июль'):
        print('Ваш знак зодиака: Рак')
    elif (day >= 23 and month == 'Июль') or (day <= 22 and month == 'Август'):
        print('Ваш знак зодиака: Лев')
    elif (day >= 23 and month == 'Август') or (day <= 22 and month == 'Сентябрь'):
        print('Ваш знак зодиака: Дева')
    elif (day >= 23 and month == 'Сентябрь') or (day <= 22 and month == 'Октябрь'):
        print('Ваш знак зодиака: Весы')
    elif (day >= 23 and month == 'Октябрь') or (day <= 21 and month == 'Ноябрь'):
        print('Ваш знак зодиака: Скорпион')
    elif (day >= 22 and month == 'Ноябрь') or (day <= 21 and month == 'Декабрь'):
        print('Ваш знак зодиака: Стрелец')
    elif (day >= 22 and month == 'Декабрь') or (day <= 19 and month == 'Январь'):
        print('Ваш знак зодиака: Козерог')
    elif (day >= 20 and month == 'Январь') or (day <= 18 and month == 'Февраль'):
        print('Ваш знак зодиака: Водолей')
    elif (day >= 19 and month == 'Февраль') or (day <= 20 and month == 'Март'):
        print('Ваш знак зодиака: Рыбы')
    else:
        print('Данные неверно введены')

# Задание 4
def task4():
    width = int(input('введите ширину товара'))
    length = int(input('введите длинну товара'))
    height = int(input('введите высоту товара'))
    if width <= 15 and length <= 15 and height <= 15:
        print('Коробка №1')
    elif width > 200 or length > 200 or height > 200:
        print('Коробка для лыж')
    elif (width > 15 and width < 50) or (length > 15 and length < 50) or (height > 15 and height < 50):
        print('Коробка №2')
    else:
        print('Коробка №3')

def task5():
    number = str(input('Номер билета'))
    if len(number) < 6 or len(number) > 6:
        print('Неправильный номер билета')
        task5()
    else:
        if int(number[0])+int(number[1])+int(number[2]) == int(number[3])+int(number[4])+int(number[5]):
            print('Счасливый билет')
        else:
            print('Несчасливый билет')


tasknum = int(input('введите номер задания'))
if tasknum == 1:
    task1()
elif tasknum == 2:
    task2()
elif tasknum == 3:
    task3()
elif tasknum == 4:
    task4()
elif tasknum == 5:
    task5()