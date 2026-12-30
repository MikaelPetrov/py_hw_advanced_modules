# Проект: пакеты, дата и зависимости

## Структура

```
application/
    __init__.py        — делает папку пакетом (файл пустой)
    salary.py          — calculate_salary()
    db/
        __init__.py    — делает папку пакетом (файл пустой)
        people.py      — get_employees()
main.py                — обычный импорт функций
requirements.txt       — зависимости проекта
.gitignore             — что не коммитим
dirty_main.py          — то же, что main.py, но через `import *`
```

## Зачем нужны `__init__.py`

Файл `__init__.py` (даже пустой) помечает папку как **пакет** — с ним работают
`from application.salary import calculate_salary` и
`from application.db.people import get_employees`.
Без `__init__.py` импорт «как модуля» надёжен не на всех версиях Python
(начиная с 3.3 есть namespace-пакеты, но с явным `__init__.py` поведение
предсказуемее и понятнее). Поэтому его **держат в репозитории**, а не игнорируют.

## Почему не в `.gitignore`

- `application/` и `application/db/` — это исходный код: без папок проект не работает;
- `__init__.py` — часть кода, а не мусор сборки. Если его заигнорировать,
  у клонировавших репозиторий импорты сломаются.

В `.gitignore` обычно попадает только то, что генерируется: `__pycache__/`,
`*.pyc`, виртуальные окружения (`.venv/`, `venv/`), файлы IDE (`.idea/`, `.vscode/`).
Этот список уже прописан в `.gitignore`:

```
__pycache__/
*.pyc
.venv/
venv/
.idea/
.vscode/
.syntx/
```

## Запуск

```bash
pip install -r requirements.txt
python main.py
python dirty_main.py
```

Оба скрипта печатают текущую дату (формат `ДД.ММ.ГГГГ`) и вызывают
`calculate_salary()` и `get_employees()`.

## Разница между main.py и dirty_main.py

- `main.py` — явный импорт конкретных функций;
- `dirty_main.py` — `from ... import *`. Так короче, но загрязняет пространство
  имён и скрывает, что именно используется; в реальном коде так делать не стоит.
