# Справочник: этап 3

Примеры — про фильмы и заметки, НЕ про викторину.

## Формат JSON
Файл `movies.json`:
```json
[
    {"title": "Интерстеллар", "year": 2014},
    {"title": "Начало", "year": 2010}
]
```
| JSON | Python |
|---|---|
| `[ ]` | список |
| `{ }` | словарь |
| `"текст"` (только двойные кавычки) | строка |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

Запятая после последнего элемента — ошибка `json.decoder.JSONDecodeError`.

## import json
В самом верху файла:
```python
import json
```

## Прочитать JSON-файл
```python
with open("movies.json", "r", encoding="utf-8") as f:
    movies = json.load(f)

print(movies[0]["title"])    # Интерстеллар
```
- `f` — открытый файл, живёт только внутри блока `with`.
- `encoding="utf-8"` — чтобы русские буквы читались правильно. Пиши всегда.

## Записать JSON-файл
```python
notes = [{"text": "Купить хлеб"}, {"text": "Позвонить бабушке"}]

with open("notes.json", "w", encoding="utf-8") as f:
    json.dump(notes, f, ensure_ascii=False, indent=4)
```
- `"w"` **стирает** файл и пишет заново. Если файла нет — создаёт.
- `ensure_ascii=False` — русские буквы как есть, а не `\u041a...`.
- `indent=4` — красиво, с отступами (необязательно).

## try / except
```python
try:
    with open("settings.json", "r", encoding="utf-8") as f:
        settings = json.load(f)
except FileNotFoundError:
    settings = {}      # файла нет — начинаем с пустого
```
- В `try` — то, что может сломаться.
- В `except ИмяОшибки:` — что делать, если сломалось **именно так**.
- Если ошибки не было, `except` пропускается.

## Где Python ищет файл
`open("movies.json")` ищет файл в **текущей папке** — той, из которой запущена
программа. Её видно в терминале: `PS C:\...\src>`.
- VS Code обычно запускает из папки, где лежит `.py` файл. Тогда клади JSON рядом.
- Если запускаешь из другой папки — пиши путь: `open("src/movies.json")`.

## Найти максимум циклом
```python
movies = [{"title": "А", "rating": 7}, {"title": "Б", "rating": 9}]

best = movies[0]
for m in movies:
    if m["rating"] > best["rating"]:
        best = m
print(best["title"])    # Б
```
Внимание: если список пустой, `movies[0]` даст `IndexError`. Проверь `len()` заранее.

## Бонус: sorted с key
```python
by_rating = sorted(movies, key=lambda m: m["rating"], reverse=True)
```
- `sorted` возвращает **новый** отсортированный список.
- `key=lambda m: m["rating"]` — «сортируй по рейтингу». `lambda` — короткая
  безымянная функция: получает `m`, возвращает `m["rating"]`.
- `reverse=True` — от большего к меньшему.
- Первые три элемента: `by_rating[:3]` (срез: с начала до индекса 3, не включая).

## Частые ошибки
| Ошибка | Причина |
|---|---|
| `FileNotFoundError` | файла нет или он в другой папке |
| `json.decoder.JSONDecodeError` | ошибка в JSON: лишняя запятая, одинарные кавычки, пустой файл |
| `\u0410\u0434...` в файле | забыл `ensure_ascii=False` |
| старые данные пропали | записал в режиме `"w"` только новое, без старого |
| `ValueError: I/O operation on closed file` | работаешь с `f` после блока `with` |
