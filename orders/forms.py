
from django import forms
from .models import FoodOrder

class FoodOrderForm(forms.ModelForm):

    class Meta:
        model = FoodOrder
        fields = [
            'customer_name',
            'food_item',
            'quantity',
            'price',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Enter customer name'
            }),
            'food_item': forms.TextInput(attrs={
                'placeholder': 'Enter food item'
            }),
            'quantity': forms.NumberInput(attrs={
                'min': 1
            }),
            'price': forms.NumberInput(attrs={
                'min': 1
            }),
        }
