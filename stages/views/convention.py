from django.shortcuts import get_object_or_404, redirect, render

from ..models import Stage


from django.contrib.auth.decorators import login_required, permission_required

from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML


@login_required
@permission_required("stages.view_convention", raise_exception=True)
def convention_pdf(request, id_stage):
    stage = get_object_or_404(Stage, pk=id_stage,etudiants__user=request.user)

    html_string = render_to_string(
        "stages/convention_pdf.html",
        {"invoice": stage},
    )

    pdf_bytes = HTML(
        string=html_string,
        base_url=request.build_absolute_uri("/"),
    ).write_pdf()

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = 'inline; filename="invoice.pdf"'
    return response
