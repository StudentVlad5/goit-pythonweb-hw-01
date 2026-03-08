vehicle_factory/
│
├── src/ # Пакет із логікою фабрики
│ ├── **init**.py # Робить папку пакетом
│ ├── base.py # Абстракції (Vehicle, VehicleFactory)
│ ├── models.py # Реалізації Car та Motorcycle
│ └── factories.py # Реалізації US та EU фабрик
│
└── main.py # Точка входу для запуску

library_system/
│
├── src/ # Пакет для керування бібліотекою
│ ├── **init**.py # Порожній
│ ├── models.py # Клас Book (SRP)
│ ├── interfaces.py # LibraryInterface (ISP/LSP)
│ ├── storage.py # Клас Library (Реалізація сховища)
│ └── service.py # Клас LibraryManager (DIP/Бізнес-логіка)
│
└── main.py # Точка входу та CLI-інтерфейс
