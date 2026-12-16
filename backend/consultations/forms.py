from django import forms

from patients.models import Visite
from .models import Consultation


class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = [
            "visite",
            "date_consultation",
            "motif",
            "observations",
            "diagnostic",
        ]
        widgets = {
            "visite": forms.Select(attrs={"class": "form-control"}),
            "date_consultation": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local",
                },
                format="%Y-%m-%dT%H:%M",
            ),
            "motif": forms.Textarea(attrs={
                "class": "form-control", "rows": 3,
            }),
            "observations": forms.Textarea(attrs={
                "class": "form-control", "rows": 4,
            }),
            "diagnostic": forms.Textarea(attrs={
                "class": "form-control", "rows": 4,
            }),
        }

    def __init__(self, *args, patient, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["visite"].queryset = Visite.objects.filter(
            patient=patient
        ).order_by("-date_arrivee")
        self.fields["date_consultation"].input_formats = [
            "%Y-%m-%dT%H:%M",
        ]
