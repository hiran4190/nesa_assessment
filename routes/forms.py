from django import forms
from .models import AirportNode


class AirportNodeForm(forms.ModelForm):
    class Meta:
        model = AirportNode
        fields = ['code', 'parent', 'distance_from_parent', 'position']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. A'}),
            'parent': forms.Select(attrs={'class': 'form-select'}),
            'distance_from_parent': forms.NumberInput(attrs={'class': 'form-control'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
        }


class NthNodeForm(forms.Form):
    airport_code = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. H'})
    )


class BetweenAirportsForm(forms.Form):
    source = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. C'})
    )
    target = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. R'})
    )
