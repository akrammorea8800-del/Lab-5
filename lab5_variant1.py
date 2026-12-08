import re
import csv

# Задание 1. Вариант 1
with open('task1-ru.txt', encoding='utf-8-sig') as file:
    text = file.read()

words = re.findall(r'\b[а-яА-ЯёЁa-zA-Z]{3,5}\b', text)
numbers = re.findall(r'\b\d{4,}\b', text)
print('Задание 1. Слова:', words)
print('Задание 1. Числа:', numbers)

# Задание 2. Вариант 1
with open('task2.html', encoding='utf-8-sig') as file:
    text = file.read()

tags = re.findall(r'<([a-zA-Z][a-zA-Z0-9:-]*)(?=[\s/>])', text.lower())
print('Задание 2. Теги:', sorted(set(tags)))

# Задание 3
with open('task3.txt', encoding='utf-8-sig') as file:
    text = file.read()

ids = re.findall(r'(?<!\S)\d+(?!\S)', text)
surnames = re.findall(r'(?<!\S)[A-Z][a-z]+(?!\S)', text)
emails = re.findall(r'(?<!\S)[\w.+-]+@[\w.-]+\.[a-zA-Z]+(?!\S)', text)
dates = re.findall(r'(?<!\S)\d{4}-\d{2}-\d{2}(?!\S)', text)
sites = re.findall(r'https?://\S+', text)

with open('task3_normalized.csv', 'w', encoding='utf-8-sig', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['ID', 'Фамилия', 'Электронная почта', 'Дата регистрации', 'Сайт'])
    writer.writerows(zip(ids, surnames, emails, dates, sites))

# Дополнительное задание
with open('task_add.txt', encoding='utf-8-sig') as file:
    text = file.read()

dates = re.findall(r'(?<![A-Za-z0-9])(?:\d{4}[-/.]\d{2}[-/.]\d{2}|\d{2}[-/.]\d{2}[-/.]\d{4})(?![A-Za-z0-9])', text)
files = re.findall(r'(?<![A-Za-z0-9])[A-Za-z0-9][A-Za-z0-9_#()-]*\.[A-Za-z0-9]*[A-Za-z][A-Za-z0-9]*(?![A-Za-z0-9])', text)
phones = re.findall(r'(?<![A-Za-z0-9])\+\d[\d()-]{8,}\d(?![A-Za-z0-9])', text)

print('Доп. задание. Даты:', dates)
print('Доп. задание. Файлы:', files)
print('Доп. задание. Телефоны:', phones)
