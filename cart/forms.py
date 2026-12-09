from django import forms

PRODUCT_QUANTITY_CHOICES = [(i, str(i)) for i in range(1, 21)]


class CartAddProductForm(forms.Form):
    quantity = forms.TypedChoiceField(choices=PRODUCT_QUANTITY_CHOICES,
                                       coerce=int,
                                       widget=forms.NumberInput(attrs={
                                           'min': '1',
                                           'max': '20',
                                           'step': '1',
                                           'class': 'input is-size-5 has-text-centered',
                                       }))
    override = forms.BooleanField(required=False, initial=False,
                                   widget=forms.HiddenInput)