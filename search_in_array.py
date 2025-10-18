arr = list(map(int, input('Введите числа через пробел: ').split()))
X = int(input('Введите число для поиска: '))
print('Найдено' if X in arr else 'Не найдено')
