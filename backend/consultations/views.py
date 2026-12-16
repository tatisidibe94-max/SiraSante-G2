from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import roles_required
from accounts.models import User
from patients.models import Patient

from .forms import ConsultationForm
from .models import Consultation


@roles_required(User.Role.SOIGNANT)
def creer_consultation(request, id_patient):
    patient = get_object_or_404(
        Patient,
        id_patient=id_patient,
    )

    form = ConsultationForm(
        request.POST if request.method == "POST" else None,
        patient=patient,
    )

    form.instance.patient = patient
    form.instance.soignant = request.user

    if request.method == "POST" and form.is_valid():
        form.save()

        messages.success(
            request,
            "Consultation enregistrée avec succès.",
        )

        return redirect(
            "detail_patient",
            id_patient=patient.id_patient,
        )

    return render(
        request,
        "consultations/creer_consultation.html",
        {
            "patient": patient,
            "form": form,
        },
    )

@roles_required(User.Role.SOIGNANT)
def detail_consultation(request, id_consultation):
    consultation = get_object_or_404(
        Consultation.objects.select_related(
            "patient",
            "visite",
            "soignant",
        ),
        pk=id_consultation,
    )

    return render(
        request,
        "consultations/detail_consultation.html",
        {
            "consultation": consultation,
        },
    )
