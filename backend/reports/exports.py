from io import BytesIO
from pathlib import Path

from django.http import HttpResponse
from django.utils import timezone

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from patients.models import Visite
from consultations.models import Consultation
from .models import ConnexionUtilisateur


def get_report_data(date_debut, date_fin):
    visites = Visite.objects.filter(
        date_arrivee__date__gte=date_debut,
        date_arrivee__date__lte=date_fin,
    )

    consultations = Consultation.objects.filter(
        date_consultation__date__gte=date_debut,
        date_consultation__date__lte=date_fin,
    )

    connexions = (
        ConnexionUtilisateur.objects
        .filter(
            date_connexion__date__gte=date_debut,
            date_connexion__date__lte=date_fin,
        )
        .select_related("utilisateur")
        .order_by("date_connexion")
    )

    return {
        "date_debut": date_debut,
        "date_fin": date_fin,
        "nombre_urgences": visites.filter(urgence=True).count(),
        "nombre_consultations": consultations.count(),
        "patients_pris_en_charge": consultations.values(
            "patient_id"
        ).distinct().count(),
        "connexions": connexions,
    }


def export_excel(data):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Rapport mensuel"

    sheet["A1"] = "SIRASANTÉ - RAPPORT D'ACTIVITÉ"
    sheet["A1"].font = Font(bold=True, size=16)
    sheet.merge_cells("A1:D1")

    sheet["A3"] = "Période"
    sheet["B3"] = (
        f"{data['date_debut'].strftime('%d/%m/%Y')} "
        f"au {data['date_fin'].strftime('%d/%m/%Y')}"
    )

    sheet["A5"] = "INDICATEURS"
    sheet["A5"].font = Font(bold=True, color="FFFFFF")
    sheet["A5"].fill = PatternFill("solid", fgColor="24527A")

    sheet.append(["Indicateur", "Valeur", "Observation"])
    sheet.append([
        "Visites urgentes enregistrées",
        data["nombre_urgences"],
        "Visites marquées comme urgentes",
    ])
    sheet.append([
        "Patients effectivement pris en charge",
        data["patients_pris_en_charge"],
        "Patients distincts ayant eu au moins une consultation",
    ])
    sheet.append([
        "Consultations réalisées",
        data["nombre_consultations"],
        "Nombre total de consultations enregistrées",
    ])

    for cell in sheet[6]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor="D9EAF7")

    for row in sheet.iter_rows(min_row=6, max_row=9, min_col=1, max_col=3):
        for cell in row:
            cell.alignment = Alignment(vertical="center", wrap_text=True)

    start = 11
    sheet.cell(start, 1, "HISTORIQUE DES CONNEXIONS")
    sheet.cell(start, 1).font = Font(bold=True, color="FFFFFF")
    sheet.cell(start, 1).fill = PatternFill("solid", fgColor="24527A")
    sheet.merge_cells(start_row=start, start_column=1, end_row=start, end_column=4)

    headers = ["Utilisateur", "Rôle", "Connexion", "Déconnexion"]
    for col, value in enumerate(headers, 1):
        cell = sheet.cell(start + 1, col, value)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor="D9EAF7")

    for row_index, connexion in enumerate(data["connexions"], start + 2):
        sheet.cell(row_index, 1, connexion.utilisateur.username)
        sheet.cell(row_index, 2, connexion.utilisateur.get_role_display())
        sheet.cell(
            row_index, 3,
            timezone.localtime(connexion.date_connexion).strftime("%d/%m/%Y %H:%M:%S"),
        )
        sheet.cell(
            row_index, 4,
            timezone.localtime(connexion.date_deconnexion).strftime("%d/%m/%Y %H:%M:%S")
            if connexion.date_deconnexion else "Non enregistrée",
        )

    for column, width in {"A": 38, "B": 32, "C": 24, "D": 24}.items():
        sheet.column_dimensions[column].width = width

    sheet.freeze_panes = "A7"

    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    filename = (
        f"sirasante_rapport_{data['date_debut']}_"
        f"{data['date_fin']}.xlsx"
    )

    response = HttpResponse(
        output.getvalue(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


def export_pdf(data):
    output = BytesIO()

    styles = getSampleStyleSheet()
    font_path = Path(r"C:\Windows\Fonts\arial.ttf")
    bold_font_path = Path(r"C:\Windows\Fonts\arialbd.ttf")

    if font_path.exists():
        pdfmetrics.registerFont(TTFont("Arial", str(font_path)))
        if bold_font_path.exists():
            pdfmetrics.registerFont(TTFont("Arial-Bold", str(bold_font_path)))
            styles["Title"].fontName = "Arial-Bold"
        styles["Normal"].fontName = "Arial"
        styles["BodyText"].fontName = "Arial"

    document = SimpleDocTemplate(
        output,
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    elements = [
        Paragraph("SIRASANTÉ - RAPPORT D'ACTIVITÉ", styles["Title"]),
        Spacer(1, 12),
        Paragraph(
            f"<b>Période :</b> {data['date_debut'].strftime('%d/%m/%Y')} "
            f"au {data['date_fin'].strftime('%d/%m/%Y')}",
            styles["BodyText"],
        ),
        Spacer(1, 18),
        Paragraph("Indicateurs d'activité", styles["Heading2"]),
    ]

    indicators = [
        ["Indicateur", "Valeur", "Observation"],
        [
            "Visites urgentes enregistrées",
            str(data["nombre_urgences"]),
            "Visites marquées comme urgentes",
        ],
        [
            "Patients effectivement pris en charge",
            str(data["patients_pris_en_charge"]),
            "Patients distincts ayant eu au moins une consultation",
        ],
        [
            "Consultations réalisées",
            str(data["nombre_consultations"]),
            "Nombre total de consultations enregistrées",
        ],
    ]

    table = Table(indicators, colWidths=[6 * cm, 2.5 * cm, 8 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#24527A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF3F7")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    elements.extend([table, Spacer(1, 20)])

    elements.append(Paragraph("Historique des connexions", styles["Heading2"]))

    connection_rows = [
        ["Utilisateur", "Rôle", "Connexion", "Déconnexion"]
    ]

    for connexion in data["connexions"]:
        connection_rows.append([
            connexion.utilisateur.username,
            connexion.utilisateur.get_role_display(),
            timezone.localtime(connexion.date_connexion).strftime("%d/%m/%Y %H:%M"),
            timezone.localtime(connexion.date_deconnexion).strftime("%d/%m/%Y %H:%M")
            if connexion.date_deconnexion else "Non enregistrée",
        ])

    connection_table = Table(
        connection_rows,
        colWidths=[3.5 * cm, 4 * cm, 4 * cm, 4 * cm],
        repeatRows=1,
    )
    connection_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#24527A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF3F7")]),
    ]))
    elements.append(connection_table)

    document.build(elements)
    output.seek(0)

    filename = (
        f"sirasante_rapport_{data['date_debut']}_"
        f"{data['date_fin']}.pdf"
    )

    response = HttpResponse(output.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response
