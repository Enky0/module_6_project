from django.core.management.base import BaseCommand
from catalog.models import Category, Product


class Command(BaseCommand):
    help = 'add categories and products to database'

    def handle(self, *args, **options):
        # удаление существующих данных
        Category.objects.all().delete()
        Product.objects.all().delete()

        # создание категорий
        categories = [
            {'name': 'Одежда', 'description': 'Товары одежды'},
            {'name': 'Спорттовары', 'description': 'Спортивный инвентарь'},
        ]

        for categories_data in categories:
            category, created = Category.objects.get_or_create(**categories_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Category successfully added: {category.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Book already exists: {category.name}'))

        # запись категорий в переменную для использования в коде создании продуктов
        clothes_category = Category.objects.get(name='Одежда')
        sport_inventory_category = Category.objects.get(name='Спорттовары')

        # создание продуктов
        products = [
            {'name': 'Футболка', 'description': 'Футболка черного цвета.', 'image': None, 'category': clothes_category,
             'price': '1000.00'},
            {'name': 'Рубашка', 'description': 'Рубашка белого цвета.', 'image': None, 'category': clothes_category,
             'price': '1200.00'},
            {'name': 'Гантель 1кг', 'description': 'Материал: перья', 'image': None,
             'category': sport_inventory_category, 'price': '100.00'},
            {'name': 'Гантель 10кг', 'description': 'Материал: сталь', 'image': None,
             'category': sport_inventory_category, 'price': '1000.00'},
        ]

        for products_data in products:
            product, created = Product.objects.get_or_create(**products_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Product successfully added: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Product already exists: {product.name}'))
