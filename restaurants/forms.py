from django import forms
from .models import Restaurant

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'specialization', 'address', 'website', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Наприклад: La Spezia',
                'id': 'id_name',
            }),
            'specialization': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Наприклад: італійська, французька, сімейна',
                'id': 'id_specialization',
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Наприклад: вул. Хрещатик, 15',
                'id': 'id_address',
            }),
            'website': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'Наприклад: https://laspezia.ua',
                'id': 'id_website',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Наприклад: +380441234567',
                'id': 'id_phone',
            }),
        }
