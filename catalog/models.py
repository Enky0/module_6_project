from django.db import models

from users.models import BaseUser


# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50, verbose_name='Наименование')
    description = models.TextField(verbose_name='Описание')

    def __str__(self):
        return (f"Название категории: {self.name}\n"
                f"Описание категории: {self.description}")

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'


class Product(models.Model):
    name = models.CharField(max_length=50, verbose_name='Наименование')
    description = models.TextField(verbose_name='Описание')
    image = models.ImageField(upload_to='photos/', verbose_name='Фотография')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата последнего изменения')
    is_published = models.BooleanField(default=False, verbose_name='Опубликовано')
    owner = models.ForeignKey(BaseUser,
                              verbose_name='Владелец',
                              on_delete=models.SET_NULL,
                              null=True,
                              blank=True)

    def __str__(self):
        return (f"Название продукта: {self.name}\n"
                f"Описание продукта: {self.description}\n"
                f"Изображение продукта: {self.image}\n"
                f"Категория продукта: {self.category}\n"
                f"Цена продукта: {self.price}\n"
                f"Товар добавлен: {self.created_at}\n"
                f"Товар обновлен: {self.updated_at}"
                f"Товар опубликован: {self.is_published}")

    class Meta:
        verbose_name = 'продукт'
        verbose_name_plural = 'продукты'
        permissions = [
            ('can_unpublish_product', 'Возможность снимать с публикации товары'),
        ]
