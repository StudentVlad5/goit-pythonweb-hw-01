# Python Homework: Patterns & SOLID

## Цей проєкт містить два практичних завдання:

### Завдання 1:

Реалізація патерну "Абстрактна фабрика" для створення транспортних засобів з різними регіональними специфікаціями (US/EU).

### Завдання 2:

Рефакторинг системи управління бібліотекою згідно з принципами SOLID.

В обох завданнях використано сувору типізацію, логування (logging) та форматування коду за допомогою black.

## Інсталяція

1. Клонування проєкту:

```
git clone https://github.com/StudentVlad5/goit-pythonweb-hw-01
cd goit-pythonweb-hw-01

```

2. Переконайтеся, що у вас встановлено Poetry
   Виконайте команду для встановлення всіх необхідних пакетів (включаючи black для розробки):

```
poetry install
```

3. Структура проєкту:

```
vehicle_factory/
│
├── src/                # Пакет із логікою фабрики
│ ├── **init**.py       # Робить папку пакетом
│ ├── base.py           # Абстракції (Vehicle, VehicleFactory)
│ ├── models.py         # Реалізації Car та Motorcycle
│ └── factories.py      # Реалізації US та EU фабрик
│
└── main.py             # Точка входу для запуску
library_system/
│
├── src/                # Пакет для керування бібліотекою
│ ├── **init**.py       # Робить папку пакетом
│ ├── models.py         # Клас Book (SRP)
│ ├── interfaces.py     # LibraryInterface (ISP/LSP)
│ ├── storage.py        # Клас Library (Реалізація сховища)
│ └── service.py        # Клас LibraryManager (DIP/Бізнес-логіка)
│
└── main.py             # Точка входу та CLI-інтерфейс
```

4. Для запуску проєктів використовуйте команди:

```
poetry run python -m vehicle_factory.main
poetry run python -m library_system.main

```

5. Для перевірки або автоматичного виправлення форматування коду згідно зі стандартами PEP 8 (використовуючи black):

```
poetry run black .
```

## Технології

- Python 3.13+
- Poetry (Environment & Dependency Manager)
- Logging (Стандартна бібліотека Python)
- Black (Code Formatter)
