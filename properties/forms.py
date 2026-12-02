from django import forms

from .models import Property, DealRequest


class PropertyFilterForm(forms.Form):
    q = forms.CharField(label='Название', required=False, max_length=100)
    city = forms.CharField(label='Город', required=False, max_length=100)
    deal_type = forms.ChoiceField(
        label='Тип сделки', required=False,
        choices=[('', 'Любая')] + Property.DEAL_CHOICES
    )


