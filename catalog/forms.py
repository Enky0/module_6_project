from django import forms
from django.core.exceptions import ValidationError
from .models import Product

CENSORED_WORDS = ['казино', 'криптовалюта', 'крипта', 'биржа', 'дешево',
                  'бесплатно', 'обман', 'полиция', 'радар']


class ProductForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ProductForm, self).__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите название продукта'
        })

        self.fields['description'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите описание продукта'
        })

        self.fields['price'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите цену продукта'
        })

        self.fields['image'].widget.attrs.update({
            'class': 'form-control'
        })

        self.fields['category'].widget.attrs.update({
            'class': 'form-control'
        })

    def clean_name(self):
        name = self.cleaned_data.get('name')

        for word in CENSORED_WORDS:
            if word in name.lower():
                raise ValidationError(f'Слово "{name}" запрещенно')

        return name

    def clean_description(self):
        description = self.cleaned_data.get('description')
        description_word_list = description.split()
        catched_not_allowed_words = []

        for word in description_word_list:
            for not_allowed_word in CENSORED_WORDS:
                if not_allowed_word.lower() in word.lower():
                    catched_not_allowed_words.append(not_allowed_word)

        if catched_not_allowed_words:
            raise ValidationError(f'В описании есть запрещенные слова: {catched_not_allowed_words}')

        return description

    def clean_price(self):
        price = self.cleaned_data.get('price')

        if price <= 0:
            raise ValidationError('Цена должна быть больше нуля')

        return price

    def clean_image(self):
        image = self.cleaned_data.get('image')
        file_extension = image.name.split('.')[-1].lower()

        max_size = 5 * 1024 * 1024
        allowed_extensions = ['jpeg', 'png']

        if image.size > max_size:
            raise ValidationError('Файл превышает допустимый размер: 5MB')

        if file_extension not in allowed_extensions:
            raise ValidationError('Файл должен быть формата .jpeg или .png')

        return image

    class Meta:
        model = Product
        exclude = ['created_at', 'updated_at', 'owner']
