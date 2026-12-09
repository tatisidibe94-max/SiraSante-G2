from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Patient
from .forms import PatientForm


def creer_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(
                request,
                f"Dossier créé avec succès ! Numéro attribué : {patient.numero_dossier}"
            )
            return redirect('detail_patient', id_patient=patient.id_patient)
    else:
        form = PatientForm()

    return render(request, 'patients/creer_patient.html', {'form': form})


def detail_patient(request, id_patient):
    patient = get_object_or_404(Patient, id_patient=id_patient)
    return render(request, 'patients/detail_patient.html', {'patient': patient})
