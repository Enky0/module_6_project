from django.http import HttpResponse

from catalog.models import Product
from django.views.generic import DetailView, ListView, TemplateView


# Create your views here.


class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'


class ProductListView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'


class ContactsView(TemplateView):
    template_name = "catalog/contacts.html"

    def post(self, request, *args, **kwargs):
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        print(f"Name: {name}, phone: {phone}, message: {message}")

        return HttpResponse(f"Спасибо, {name}! Ваши данные получены.")
