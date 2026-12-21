

import pytest
from django.urls import reverse
from stages.models import Convention


def test_un_anonyme_est_renvoye_a_la_connexion_pour_telecharger_une_convention(client, stage):
    Convention.objects.create(stage=stage)

    url = reverse("stages:telecharger_convention", args=[stage.id]) 
    response = client.get(url)

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/comptes/login")




def test_etudiant_du_stage_peut_telecharger_la_convention(client, stage, etudiant):
    Convention.objects.create(stage=stage)
    client.force_login(etudiant.user)

    response = client.get(f"/stages/{stage.id}/convention.pdf")

    assert response.status_code == 200
    assert response.headers["Content-Type"] == "application/pdf"
    assert response.content.startswith(b"%PDF")

def test_autre_etudiant_ne_peut_pas_telecharger_la_convention(client, stage, etudiant2):
    Convention.objects.create(stage=stage)
    client.force_login(etudiant2.user)

    response = client.get(f"/stages/{stage.id}/convention.pdf")

    assert response.status_code == 404