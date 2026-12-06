# Справочник: этап 2

Примеры — про покупки, фильмы и погоду, НЕ про викторину.

## Списки (`list`)
```python
fruits = ["яблоко", "банан", "киви"]
print(fruits[0])        # "яблоко" — индексы с нуля
print(fruits[-1])       # "киви" — с конца
print(len(fruits))      # 3 — длина списка
fruits.append("груша")  # добавить в конец
empty = []              # пустой список
```
Индекс, которого нет (`fruits[10]`), → ошибка `IndexError`.

## Проверка «есть ли в списке» — `in`
```python
if "банан" in fruits:
    print("Банан есть")
```

## for по списку
```python
for fruit in fruits:      # fruit по очереди = каждый элемент
    print(fruit)
```

## Словари (`dict`)
```python
movie = {"title": "Интерстеллар", "year": 2014}
print(movie["title"])        # "Интерстеллар" — по ключу
movie["rating"] = 9          # добавить/изменить пару
print(len(movie))            # 3 — сколько пар
```
Ключа нет (`movie["genre"]`) → ошибка `KeyError`. Проверь опечатки в ключах.

## Список словарей
```python
movies = [
    {"title": "Интерстеллар", "year": 2014},
    {"title": "Начало", "year": 2010},
]
for m in movies:
    print(m["title"], m["year"])
```
Запятые между словарями обязательны.

## Функции
```python
def greet(city):                 # def, имя, параметр в скобках, двоеточие
    return f"Погода в {city}"    # return отдаёт результат

text = greet("Астана")           # вызов: результат попал в text
print(text)
```
- Без `return` функция возвращает `None` (ничего).
- После `return` функция **сразу заканчивается**, код ниже в ней не выполнится.
- Параметров может быть несколько: `def add(a, b):`
- Функцию нужно описать **до** того, как вызываешь (выше в файле).

## Вернуть два значения
```python
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([3, 9, 1])   # low = 1, high = 9
```

## Область видимости
Переменная, созданная **внутри** функции, снаружи не видна:
```python
def make():
    secret = 42
make()
print(secret)     # NameError!
```
Нужно значение снаружи — верни его через `return`.

## Модуль random
`import` подключает готовый модуль. Пишется в самом верху файла.
```python
import random

cards = ["A", "K", "Q"]
random.shuffle(cards)          # перемешать список (меняет сам список)
print(random.choice(cards))    # один случайный элемент
```

## Частые ошибки
| Ошибка | Причина |
|---|---|
| `IndexError: list index out of range` | индекс больше, чем элементов в списке |
| `KeyError: 'qestion'` | опечатка в ключе словаря |
| `NameError` у переменной из функции | она живёт только внутри функции |
| `TypeError: ... missing 1 required positional argument` | при вызове не передал параметр |
| в переменной `None` | забыл `return` в функции |
