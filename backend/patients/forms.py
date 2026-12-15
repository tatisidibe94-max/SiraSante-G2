from django import forms
from .models import Patient, Visite

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['nom', 'prenom', 'date_naissance', 'sexe', 'adresse', 'telephone', 'numero_contact']
        widgets = {
            'nom': forms.TextInput(attrs={'placeholder': 'Ex: Traoré'}),
            'prenom': forms.TextInput(attrs={'placeholder': 'Ex: Aminata'}),
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
            'adresse': forms.TextInput(attrs={'placeholder': 'Ex: Bako Djikoroni, Rue 412'}),
            'telephone': forms.TextInput(attrs={'placeholder': 'Ex: 76 12 34 56'}),
            'numero_contact': forms.TextInput(attrs={'placeholder': 'Contact d’urgence (facultatif)'}),
        }

class VisiteForm(forms.ModelForm):
    class Meta:
        model = Visite
        fields = ['service', 'assurance', 'urgence', 'motif_urgence']
        widgets = {
            'assurance': forms.TextInput(attrs={'placeholder': 'Ex: AMO, Mutuelle ou Aucune'}),
            'motif_urgence': forms.Textarea(attrs={'rows': 2, 'placeholder': 'À remplir uniquement en cas d’urgence'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        urgence = cleaned_data.get("urgence")
        motif = (cleaned_data.get("motif_urgence") or "").strip()

        if urgence and not motif:
            self.add_error(
                "motif_urgence",
                "Le motif est obligatoire pour une visite en urgence.",
            )

        cleaned_data["motif_urgence"] = motif
        return cleaned_data
