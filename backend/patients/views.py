import uuid
import base64
from io import BytesIO

import qrcode

from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from accounts.decorators import roles_required
from accounts.models import User
from consultations.models import Consultation

from .models import Patient
from .forms import PatientForm, VisiteForm


SESSION_DOUBLONS = "patient_doublons_en_attente"


def rechercher_doublons(donnees):
    nom = donnees["nom"].strip()
    prenom = donnees["prenom"].strip()
    date_naissance = donnees["date_naissance"]
    telephone = donnees["telephone"].strip()

    return Patient.objects.filter(
        nom__iexact=nom,
        prenom__iexact=prenom,
        date_naissance=date_naissance,
        telephone=telephone,
    ).order_by("numero_dossier")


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
        patients = Patient.objects.none()

    return render(request, "patients/rechercher_patients.html", {
        "patients": patients,
        "query": query,
    })


@roles_required(User.Role.ACCUEIL)
def creer_patient(request):
    pending = request.session.get(SESSION_DOUBLONS)

    if request.method == "POST":
        if request.POST.get("confirmer_creation") == "1":
            if not pending:
                messages.error(
                    request,
                    "La confirmation a expiré. Veuillez recommencer."
                )
                return redirect("creer_patient")

            form = PatientForm(pending["donnees"])

            if not form.is_valid():
                request.session.pop(SESSION_DOUBLONS, None)
                messages.error(
                    request,
                    "Les informations du formulaire ne sont plus valides."
                )
                return redirect("creer_patient")

            candidats = list(rechercher_doublons(form.cleaned_data))
            identifiants_actuels = sorted(
                str(patient.id_patient) for patient in candidats
            )
            identifiants_attendus = sorted(pending["candidats"])
            consultes = set(pending["consultes"])

            if (
                identifiants_actuels != identifiants_attendus
                or not set(identifiants_attendus).issubset(consultes)
            ):
                if not identifiants_actuels:
                    request.session.pop(SESSION_DOUBLONS, None)
                    messages.info(
                        request,
                        "Les dossiers candidats ne sont plus disponibles. "
                        "V?rifiez ? nouveau les informations avant de cr?er le dossier."
                    )
                    return render(request, "patients/creer_patient.html", {
                        "form": form,
                        "doublons": [],
                        "doublons_consultes": [],
                        "confirmation_autorisee": False,
                    })

                pending["candidats"] = identifiants_actuels
                pending["consultes"] = []
                pending["jeton"] = str(uuid.uuid4())
                request.session[SESSION_DOUBLONS] = pending
                request.session.modified = True

                return render(request, "patients/creer_patient.html", {
                    "form": form,
                    "doublons": candidats,
                    "doublons_consultes": [],
                    "confirmation_autorisee": False,
                    "jeton_verification": pending["jeton"],
                })

            patient = form.save()
            request.session.pop(SESSION_DOUBLONS, None)

            messages.success(
                request,
                f"Dossier créé avec succès ! "
                f"Numéro attribué : {patient.numero_dossier}"
            )
            return redirect(
                "detail_patient",
                id_patient=patient.id_patient,
            )

        form = PatientForm(request.POST)

        if form.is_valid():
            candidats = list(rechercher_doublons(form.cleaned_data))

            if candidats:
                donnees = form.cleaned_data.copy()
                donnees["date_naissance"] = (
                    donnees["date_naissance"].isoformat()
                )

                pending = {
                    "donnees": donnees,
                    "candidats": [
                        str(patient.id_patient) for patient in candidats
                    ],
                    "consultes": [],
                    "jeton": str(uuid.uuid4()),
                }

                request.session[SESSION_DOUBLONS] = pending
                request.session.modified = True

                form = PatientForm(initial=donnees)

                return render(request, "patients/creer_patient.html", {
                    "form": form,
                    "doublons": candidats,
                    "doublons_consultes": [],
                    "confirmation_autorisee": False,
                    "jeton_verification": pending["jeton"],
                })

            patient = form.save()
            request.session.pop(SESSION_DOUBLONS, None)

            messages.success(
                request,
                f"Dossier créé avec succès ! "
                f"Numéro attribué : {patient.numero_dossier}"
            )
            return redirect(
                "detail_patient",
                id_patient=patient.id_patient,
            )

    elif pending:
        donnees = pending["donnees"]
        form = PatientForm(initial=donnees)

        candidats = Patient.objects.filter(
            id_patient__in=pending["candidats"]
        ).order_by("numero_dossier")

        consultes = set(pending["consultes"])

        return render(request, "patients/creer_patient.html", {
            "form": form,
            "doublons": candidats,
            "doublons_consultes": consultes,
            "confirmation_autorisee": (
                bool(candidats)
                and set(pending["candidats"]).issubset(consultes)
            ),
            "jeton_verification": pending["jeton"],
        })

    else:
        form = PatientForm()

    return render(request, "patients/creer_patient.html", {
        "form": form,
        "doublons": [],
        "doublons_consultes": [],
        "confirmation_autorisee": False,
    })


@roles_required(
    User.Role.ACCUEIL,
    User.Role.SOIGNANT,
    User.Role.MEDECIN_CHEF,
)
def detail_patient(request, id_patient):
    patient = get_object_or_404(Patient, id_patient=id_patient)

    pending = request.session.get(SESSION_DOUBLONS)
    jeton = request.GET.get("verification_doublon")

    if (
        pending
        and jeton == pending.get("jeton")
        and str(patient.id_patient) in pending["candidats"]
    ):
        consultes = set(pending["consultes"])
        consultes.add(str(patient.id_patient))
        pending["consultes"] = list(consultes)
        request.session[SESSION_DOUBLONS] = pending
        request.session.modified = True

    visites = patient.visites.all().order_by("-date_arrivee")

    consultations = None
    if request.user.role == User.Role.SOIGNANT:
        consultations = Consultation.objects.filter(
            patient=patient
        ).select_related("soignant", "visite")


    # Le QR code contient uniquement l'URL de la fiche patient.
    url_fiche = request.build_absolute_uri(request.path)
    image_qr = qrcode.make(url_fiche)
    buffer = BytesIO()
    image_qr.save(buffer, format="PNG")
    qr_code_data = (
        "data:image/png;base64,"
        + base64.b64encode(buffer.getvalue()).decode("ascii")
    )

    retour_verification = bool(
        pending
        and jeton == pending.get("jeton")
        and str(patient.id_patient) in pending.get("candidats", [])
    )

    return render(request, "patients/detail_patient.html", {
        "patient": patient,
        "visites": visites,
        "consultations": consultations,
        "qr_code_data": qr_code_data,
        "retour_verification_doublon": retour_verification,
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
