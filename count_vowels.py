text = input('Введите строку: ').lower()
vowels = 'аеёиоуыэюя'
print('Количество гласных:', sum(ch in vowels for ch in text))
