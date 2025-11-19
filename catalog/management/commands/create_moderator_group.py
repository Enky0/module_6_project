from django.core.exceptions import ObjectDoesNotExist
from django.core.management import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from catalog.models import Product


class Command(BaseCommand):
    help = 'create product moderator group'

    def handle(self, *args, **options):
        try:
            # создание или получение группы
            group, created = Group.objects.get_or_create(name='Модератор продуктов')

            # получение прав модели Product
            content_type = ContentType.objects.get_for_model(Product)

            # права для группы
            unpublish_perm = Permission.objects.get(content_type=content_type, codename='can_unpublish_product')
            delete_perm = Permission.objects.get(content_type=content_type, codename='delete_product')

            # удаление лишних прав
            group.permissions.clear()

            # добавление прав в группу
            group.permissions.add(unpublish_perm, delete_perm)

            if created:
                self.stdout.write(self.style.SUCCESS('Группа создана успешно'))
            else:
                self.stdout.write(self.style.WARNING('Группа уже существует'))

        except ObjectDoesNotExist as e:
            self.stdout.write(self.style.ERROR(f'Ошибка: право {e} не найдено, проверьте выполнены ли миграции'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ошибка: {e}'))
