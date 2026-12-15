from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q

from accounts.decorators import roles_required
from accounts.models import User

from .models import Patient
from .forms import PatientForm, VisiteForm


@roles_required(
    User.Role.ACCUEIL,
    User.Role.SOIGNANT,
    User.Role.MEDECIN_CHEF,
)
def rechercher_patients(request):
    query = request.GET.get("q", "").strip()

    if query:
        patients = Patient.objects.filter(
            Q(nom__icontains=query)
            | Q(prenom__icontains=query)
            | Q(telephone__icontains=query)
            | Q(numero_dossier__icontains=query)
        ).order_by("-date_creation")
    else:
        patients = Patient.objects.all().order_by("-date_creation")[:20]

    return render(request, "patients/rechercher_patients.html", {
        "patients": patients,
        "query": query,
    })


@roles_required(User.Role.ACCUEIL)
def creer_patient(request):
    doublon_existant = None

    if request.method == "POST":
        form = PatientForm(request.POST)
        forcer_creation = request.POST.get("forcer_creation") == "1"

        if form.is_valid():
            nom = form.cleaned_data["nom"].strip()
            date_naissance = form.cleaned_data["date_naissance"]
            telephone = form.cleaned_data["telephone"].strip()

            if not forcer_creation:
                doublon_existant = Patient.objects.filter(
                    nom__iexact=nom,
                    date_naissance=date_naissance,
                    telephone=telephone,
                ).first()

            if doublon_existant:
                messages.warning(
                    request,
                    f"Doublon détecté (RG02) : "
                    f"{doublon_existant.prenom} {doublon_existant.nom} "
                    f"({doublon_existant.numero_dossier}) existe déjà."
                )
            else:
                patient = form.save()
                messages.success(
                    request,
                    f"Dossier créé avec succès ! "
                    f"Numéro attribué : {patient.numero_dossier}"
                )
                return redirect(
                    "detail_patient",
                    id_patient=patient.id_patient,
                )
    else:
        form = PatientForm()

    return render(request, "patients/creer_patient.html", {
        "form": form,
        "doublon_existant": doublon_existant,
    })


@roles_required(
    User.Role.ACCUEIL,
    User.Role.SOIGNANT,
    User.Role.MEDECIN_CHEF,
)
def detail_patient(request, id_patient):
    patient = get_object_or_404(Patient, id_patient=id_patient)
    visites = patient.visites.all().order_by("-date_arrivee")

    return render(request, "patients/detail_patient.html", {
        "patient": patient,
        "visites": visites,
    })


@roles_required(User.Role.ACCUEIL)
def enregistrer_visite(request, id_patient):
    patient = get_object_or_404(Patient, id_patient=id_patient)

    if request.method == "POST":
        form = VisiteForm(request.POST)

        if form.is_valid():
            visite = form.save(commit=False)
            visite.patient = patient
            visite.agent_reception = request.user
            visite.save()

            messages.success(
                request,
                f"Visite enregistrée pour {patient.prenom} "
                f"{patient.nom} ({visite.get_service_display()})."
            )

            return redirect(
                "detail_patient",
                id_patient=patient.id_patient,
            )
    else:
        form = VisiteForm()

    return render(request, "patients/enregistrer_visite.html", {
        "patient": patient,
        "form": form,
    })
