# тернировка работы с функциями через написание калькулятора

print('Привет! С помощью меня ты сможешь произвести вычисления уравнений!')

def plus(a, b):
    return f'При сложении {a} и {b} результат равен {a + b}'


def minus(a, b):
    return f'При выичтании {b} из {a} результат равен {a - b}'

def mult(a, b):
   return f'При умножении {a} на {b} результат равен {a * b}'

def div(a, b):
    return f'При делении {a} на {b} результат равен {a / b}'

def exp(a, b):
    return f'Число {a} в степени {b} равно {(a) ** (b)}'

def root(a):
    result = a ** 0.5
    if a > 0 or a == 0:
        return f'Корень из {a} равен {a ** 0.5}'
    else:
        return f'Корень из {a} равен {result * -1}i'


while True:
    start = input('Список комнд:\n 1 - сложение\n 2 - вычитание\n 3 - умножение\n 4 - деление\n 5 - возведение в степень\n 6 - нахождение корня числа\n 0 - завершение работы\nВыбери команду: ')
    if start == '0':
        print('Спасибо за работу! Не забывай практиковаться в математике!')
        break

    elif start == '1':
        while True:
            try:
                a = float(input('Введи первое число для сложения: '))
                b = float(input('Введи второе число для сложения: '))
                print(plus(a, b))
                break
            except ValueError:
                print('УУУПС! Введено не число =) Попробуй заново!')

    elif start == '2':
        while True:
            try:
                a = float(input('Введи число, ИЗ которого будем вычитать: '))
                b = float(input('Введи число, которое будем вычитать: '))
                print(minus(a, b))
                break
            except ValueError:
                print('УУУПС! Введено не число =) Попробуй заново!')

    elif start == '3':
        while True:
            try:
                a = float(input('Введи первое число для умножения: '))
                b = float(input('Введи второе число для умножения: '))
                print(mult(a, b))
                break
            except ValueError:
                print('УУУПС! Введено не число =) Попробуй заново!')

    elif start == '4':
        while True:
            try:
                a = float(input('Введи число, КОТОРОЕ будем делить: '))
                b = float(input('Введи число, НА КОТОРОЕ будем делить: '))
                print(div(a, b))
                break
            except ValueError:
                print('УУУПС! Введено не число =) Попробуй заново!')
            except ZeroDivisionError:
                print('Упс! Делить на ноль — это как пытаться улететь в космос на пылесосе. Не выйдет!')
        
    elif start == '5':
        while True:
            try:
                a = float(input('Введи число, КОТОРОЕ будем возводить в степень: '))
                b = float(input('Введи число, В КАКУЮ степень будем возводить: '))
                print(exp(a, b))
                break
            except ValueError:
                print('УУУПС! Введено не число =) Попробуй заново!')
            except ZeroDivisionError:
                print('Ноль в отрицательной степени: по факту ты делишь 1 на 0, а делить на ноль — это как попытка улететь в космос на лобстере!')
        
    elif start == '6':
        while True:
            try:
                a = float(input('Введи число, у КОТОРОГО будем искать корень: '))
                print(root(a))
                break
            except ValueError:
                print('УУУПС! Введено не число =) Попробуй заново!')
        
    else:
        print('Такой команды ещё не изобрели 😁')