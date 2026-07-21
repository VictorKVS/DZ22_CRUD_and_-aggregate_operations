# 🛒 Каталог товаров | DZ22 CRUD и агрегатные операции

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2.16-green.svg)](https://www.djangoproject.com/)
[![Status](https://img.shields.io/badge/Status-Completed-success.svg)]()

**Автор:** Виктор Куличенко  
**Занятие:** #22 — CRUD и агрегатные операции в Django ORM  
**Статус:** ✅ Завершён (v1.0.0)

---

## 🎯 О проекте

Полнофункциональное веб-приложение для управления каталогом товаров. Проект демонстрирует глубокое понимание Django ORM, включая реализацию полного цикла CRUD-операций через формы, сложную фильтрацию, сортировку и использование агрегатных функций (`Sum`, `Avg`, `Min`, `Max`, `Count`) для бизнес-аналитики.

---

## 🚀 Реализованный функционал

### 1. Модели и связи
- **`Category`**: Название категории.
- **`Product`**: Название, цена (с валидацией `>= 0`), описание, внешняя связь с категорией, авто-поля `created_at` и `updated_at`.

### 2. Расширенный CRUD
- Создание и редактирование товаров через `ModelForm` с Bootstrap-стилизацией.
- **Подтверждение удаления**: отдельная страница с предупреждением перед удалением записи (требование ТЗ).

### 3. Фильтрация и сортировка
- Фильтрация по категории и диапазону цен (`price__gte`, `price__lte`).
- Сортировка по цене и дате добавления (возрастание/убывание).
- Пагинация: строго 10 товаров на страницу.

### 4. Агрегатные функции и аналитика
Реализовано специальное представление `analytics_view`, которое вычисляет:
- Общую стоимость всех товаров (`Sum`).
- Среднюю, минимальную и максимальную цену по всему каталогу (`Avg`, `Min`, `Max`).
- Детальную статистику **по каждой категории**: количество товаров, общая стоимость, средняя/мин/макс цена (с использованием `annotate` и `Count`).

---

## 📸 Демонстрация интерфейса

### Список товаров и пагинация
![Список товаров](docs/screenshots/01-product-list.png)

### Фильтрация и сортировка
![Фильтрация и сортировка](docs/screenshots/02-filter-sort.png)

### Форма создания/редактирования товара
![Форма товара](docs/screenshots/03-create-form.png)

### Подтверждение удаления (Безопасность)
![Подтверждение удаления](docs/screenshots/04-delete-confirm.png)

### Страница аналитики (Агрегация данных)
![Аналитика](docs/screenshots/05-analytics.png)

### Административная панель
![Админка](docs/screenshots/06-admin.png)

---

## 🛠️ Быстрый старт

### 1. Клонирование и установка
```bash
git clone https://github.com/VictorKVS/DZ22_CRUD_and_aggregate_operations.git
cd DZ22_CRUD_and_aggregate_operations
python -m venv venv
venv\Scripts\activate  # Windows
pip install django
```
2. Миграции и тестовые данные

python manage.py migrate
python manage.py createsuperuser
python scripts/populate_db.py  # Наполнит БД 3 категориями и 10 товарами

3. Запуск сервера

python manage.py runserver

Откройте: http://127.0.0.1:8000/
Админка: http://127.0.0.1:8000/admin/ (admin1 / OsintPrime2024!)


## 🎓 Соответствие критериям оценки

| Требование | Реализация | Статус |
| :--- | :--- | :---: |
| Модели Product и Category со связью ForeignKey | `models.py` с `related_name='products'` | ✅ |
| CRUD через интерфейс с формами | `CreateView`, `UpdateView`, `ProductForm` | ✅ |
| Валидация цены (не ниже нуля) | `MinValueValidator(0)` в модели и форме | ✅ |
| Фильтрация по категории и диапазону цен | `filter(category_id=..., price__gte=..., price__lte=...)` | ✅ |
| Сортировка по цене и дате | `order_by('price', '-price', 'created_at', '-created_at')` | ✅ |
| Подсчет общей стоимости и кол-ва товаров | `aggregate(Sum('price'))`, `Count()` | ✅ |
| Статистика по категориям (средняя, мин, макс цена) | `annotate(avg=Avg(...), min=Min(...), max=Max(...))` | ✅ |
| Подтверждение перед удалением | Отдельный шаблон `product_confirm_delete.html` | ✅ |
| Использование Bootstrap для UI | Подключен CDN Bootstrap 5 во всех шаблонах | ✅ |

## 🏗️ Архитектура базы данных

### ER-диаграмма

```mermaid
erDiagram
    Category ||--o{ Product : "содержит"
    
    Category {
        int id PK "Первичный ключ"
        string name "Название категории"
    }
    
    Product {
        int id PK "Первичный ключ"
        string name "Название товара"
        decimal price "Цена (≥ 0)"
        text description "Описание"
        datetime created_at "Дата добавления"
        datetime updated_at "Дата обновления"
        int category_id FK "Связь с Category"
    }

```

## 📂 Структура проекта

```text

DZ22_CRUD_and_aggregate_operations/
├── 📄 manage.py # Точка входа Django
├── 📄 README.md # Этот файл
├── requirements.txt # Зависимости
── 📁 catalog/ # 🛒 Основное приложение
│ ├── models.py # Модели: Category, Product
│ ├── views.py # CRUD + Аналитика
│ ├── forms.py # Формы с валидацией
│ ├── urls.py # Маршруты приложения
│ ├── admin.py # Регистрация в админке
│ └── migrations/ # Миграции БД
├── 📁 config/ # ⚙️ Настройки проекта
│ ├── settings.py # Django settings
│ ├── urls.py # Главный роутер
│ └── wsgi.py # WSGI-интерфейс
├── 📁 templates/catalog/ # 🎨 HTML-шаблоны
│ ├── base.html # Базовый шаблон
│ ├── product_list.html # Список товаров
│ ├── product_form.html # Форма создания/редактирования
│ ├── product_confirm_delete.html # Подтверждение удаления
│ └── analytics.html # Страница аналитики
── 📁 scripts/ # 🔧 Вспомогательные скрипты
│ ── populate_db.py # Автонаполнение БД
└── 📁 docs/screenshots/ # 📸 Скриншоты проекта

```


🛠️ Стек технологий
Backend: Python 3.10, Django 5.2.16
База данных: SQLite
ORM: Django ORM (с аннотациями, агрегациями, валидацией)
Frontend: HTML5, Bootstrap 5
Формы: Django ModelForm с кастомной валидацией
👤 Автор
Viktor Kulichenko
Software Engineer / Information Security Specialist
GitHub
© 2024 Каталог товаров. Проект создан в рамках курса "Python-разработчик I".
