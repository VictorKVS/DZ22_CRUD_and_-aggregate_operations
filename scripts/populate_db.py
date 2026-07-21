import os
import sys
import django
import random
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from catalog.models import Category, Product

print("🧹 Очищаем старые данные...")
Product.objects.all().delete()
Category.objects.all().delete()

print("📂 Создаем категории...")
cat_electronics = Category.objects.create(name="Электроника")
cat_books = Category.objects.create(name="Книги")
cat_clothing = Category.objects.create(name="Одежда")

print("📦 Создаем товары с разными ценами...")
products_data = [
    ("Смартфон XYZ", 45000.00, "Мощный смартфон с отличной камерой", cat_electronics),
    ("Ноутбук Pro", 85000.00, "Для работы и игр", cat_electronics),
    ("Наушники беспроводные", 5000.00, "Шумоподавление", cat_electronics),
    ("Изучаем Django", 1500.00, "Лучшая книга по веб-разработке", cat_books),
    ("Clean Code", 2500.00, "Классика программирования", cat_books),
    ("Python для детей", 800.00, "Простой старт в IT", cat_books),
    ("Футболка OSINT", 1200.00, "100% хлопок", cat_clothing),
    ("Худи Developer", 3500.00, "Теплое и стильное", cat_clothing),
    ("Кроссовки Run", 6000.00, "Для бега и ходьбы", cat_clothing),
    ("Умные часы", 12000.00, "Фитнес и уведомления", cat_electronics),
]

for name, price, desc, category in products_data:
    days_ago = random.randint(0, 30)
    created = datetime.now() - timedelta(days=days_ago)
    Product.objects.create(
        name=name, price=price, description=desc, category=category,
        created_at=created, updated_at=created
    )
    print(f"  + {name} ({price} ₽)")

print("✅ База данных успешно наполнена!")
print(f"📊 Итого: {Category.objects.count()} категорий, {Product.objects.count()} товаров.")
