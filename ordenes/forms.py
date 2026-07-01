from django import forms
from .models import Cliente, Vehiculo, Mecanico, OrdenServicio


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['cedula', 'nombre', 'telefono']
        widgets = {
            'cedula':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 1234567890'}),
            'nombre':   forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 3001234567'}),
        }


class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = ['placa', 'marca', 'modelo', 'cliente']
        widgets = {
            'placa':    forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: ABC123'}),
            'marca':    forms.TextInput(attrs={'class': 'form-control'}),
            'modelo':   forms.TextInput(attrs={'class': 'form-control'}),
            'cliente':  forms.Select(attrs={'class': 'form-select'}),
        }

    def clean_placa(self):
        return self.cleaned_data['placa'].upper()


class MecanicoForm(forms.ModelForm):
    class Meta:
        model = Mecanico
        fields = ['nombre', 'especialidad', 'activo']
        widgets = {
            'nombre':       forms.TextInput(attrs={'class': 'form-control'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control'}),
            'activo':       forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class OrdenServicioForm(forms.ModelForm):
    class Meta:
        model = OrdenServicio
        fields = ['cliente', 'vehiculo', 'mecanico', 'estado', 'descripcion_problema']
        widgets = {
            'cliente':              forms.Select(attrs={'class': 'form-select'}),
            'vehiculo':             forms.Select(attrs={'class': 'form-select'}),
            'mecanico':             forms.Select(attrs={'class': 'form-select'}),
            'estado':               forms.Select(attrs={'class': 'form-select'}),
            'descripcion_problema': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean(self):
        cleaned = super().clean()
        cliente = cleaned.get('cliente')
        vehiculo = cleaned.get('vehiculo')
        if cliente and vehiculo and vehiculo.cliente != cliente:
            raise forms.ValidationError(
                'El vehículo seleccionado no pertenece al cliente indicado.'
            )
        return cleaned
