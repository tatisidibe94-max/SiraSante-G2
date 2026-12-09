from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Patient
from .forms import PatientForm

def rechercher_patients(request):
    query = request.GET.get('q', '').strip()
    if query:
        patients = Patient.objects.filter(
            Q(nom__icontains=query) |
            Q(prenom__icontains=query) |
            Q(telephone__icontains=query) |
            Q(numero_dossier__icontains=query)
        ).order_by('-date_creation')
    else:
        patients = Patient.objects.all().order_by('-date_creation')[:20]

    return render(request, 'patients/rechercher_patients.html', {
        'patients': patients,
        'query': query,
    })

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
