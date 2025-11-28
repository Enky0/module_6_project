from django.core.cache import cache

from config.settings import CACHE_ENABLED
from catalog.models import Product, Category


def get_category_products_from_cache(category_id):
    if not CACHE_ENABLED:
        return Product.objects.filter(category_id=category_id)

    key = f'category_products_{category_id}'

    products = cache.get(key)
    if products is not None:
        return products

    products = Product.objects.filter(category_id=category_id)
    cache.set(key, products, 60 * 15)
    return products
