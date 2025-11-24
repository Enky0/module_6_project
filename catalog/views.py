from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views import View

from catalog.forms import ProductForm
from catalog.models import Product, Category
from django.views.generic import DetailView, ListView, TemplateView, CreateView, UpdateView, DeleteView

from catalog.services import get_category_products_from_cache


# Create your views here.

class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        # Установка текущего пользователя как владельца
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'


class ProductListView(ListView):
    model = Product
    template_name = 'catalog/home.html'
    context_object_name = 'products'


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'

    def get_success_url(self):
        return reverse_lazy('product_detail', kwargs={'pk': self.object.pk})


class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('home')
    permission_required = 'catalog.delete_product'


class ContactsView(TemplateView):
    template_name = "catalog/contacts.html"

    def post(self, request, *args, **kwargs):
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        print(f"Name: {name}, phone: {phone}, message: {message}")

        return HttpResponse(f"Спасибо, {name}! Ваши данные получены.")


class ProductUnpublishView(PermissionRequiredMixin, View):
    permission_required = 'catalog.can_unpublish_product'

    def post(self, request, pk):
        # request не используется, но без него кидает ошибку
        product = get_object_or_404(Product, pk=pk)
        product.is_published = False
        product.save()

        return redirect('product_detail', pk=product.pk)


class CategoryProductListView(ListView):
    model = Product
    template_name = 'catalog/category_products.html'
    context_object_name = 'products'

    def get_queryset(self):
        pk = self.kwargs['pk']
        return get_category_products_from_cache(pk)

    def get_context_data(self, **kwargs):
        pk = self.kwargs['pk']

        context = super().get_context_data(**kwargs)
        context['category'] = get_object_or_404(Category, id=pk)
        context['categories'] = Category.objects.all()

        return context
