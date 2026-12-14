

from django.conf.locale import ca, et
from django.urls import reverse
from stages.models import  Candidature, Etudiant, Offre
from tests.conftest import tuteur


def test_un_anonyme_est_renvoyer_a_la_conexion(client, offre1, db,etudiant):
    
    response = client.post(
        reverse(
            "stages:candidater_offre",
            args=[offre1.id],
        ),
        data={"date_depot": "2026-12-6"},
    )

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/comptes/login")
    assert not Candidature.objects.exists()


def test_un_etudiant_candidate_en_son_propre_nom(client, offre1, etudiant):
    client.force_login(etudiant.user)
    response = client.post(
        reverse(
            "stages:candidater_offre",
            args=[offre1.id],
        ),
        data={"date_depot": "2026-12-6"},
    )

    assert response.status_code == 302
    assert Candidature.objects.get().etudiant == etudiant

def test_un_tuteur_ne_peut_pas_candidater(tuteur,client,offre1,):
    client.force_login(tuteur.user)
    response = client.post(
        reverse(
            "stages:candidater_offre",
            args=[offre1.id],
        ),
        data={"date_depot": "2026-12-6"},
    )
    
    assert response.status_code == 403


def test_un_tuteur_peut_approuver_une_candidature(tuteur,client,offre1,etudiant2):
    candidatuere = Candidature.objects.create(
        offre=offre1,
        etudiant=etudiant2,
        date_depot="2026-12-6",
    )
    client.force_login(tuteur.user)
    response = client.post(
        reverse(
            "stages:changer_statut",
            args=[offre1.id],
        ),
        data={"statut":"retenue"},
    )
    
    assert response.status_code == 302

def test_un_tuteur_concurent_en_peut_approuver_une_candidature(tuteur_concurent,client,offre1,etudiant2):
    candidatuere = Candidature.objects.create(
        offre=offre1,
        etudiant=etudiant2,
        date_depot="2026-12-6",
    )
    client.force_login(tuteur_concurent.user)
    response = client.post(
        reverse(
            "stages:changer_statut",
            args=[offre1.id],
        ),
        data={ "statut":"refusée"},
    )
    
    assert response.status_code == 404

def test_un_anonyme_ne_peut_pas_modifier_une_candidature(client,offre1,etudiant2):
    candidatuere = Candidature.objects.create(
        offre=offre1,
        etudiant=etudiant2,
        date_depot="2026-12-6",
    )

    response = client.post(
        reverse(
            "stages:changer_statut",
            args=[offre1.id],
        ),
        data={ "statut":"refusée"},
    )
    
    assert response.status_code == 302
    assert response.headers["Location"].startswith("/comptes/login")


def test_un_etudiant_ne_peut_pas_modifier_une_candidature(client,offre1,etudiant2):
    candidatuere = Candidature.objects.create(
        offre=offre1,
        etudiant=etudiant2,
        date_depot="2026-12-6",
    )
    client.force_login(etudiant2.user)
    response = client.post(
        reverse(
            "stages:changer_statut",
            args=[offre1.id],
        ),
        data={ "statut":"refusée"},
    )
    
    assert response.status_code == 403


def test_un_anonyme_est_renvoyer_a_la_conexion_si_il_tente_de_publier_une_offre(client, entreprise):
    response = client.post(
        reverse(
            "stages:publier_offre",
            
        ),
        data={"titre":"ok ok",
            "date_debut":"2026-12-6",
            "date_fin":"2027-12-12",
            "description":"Description de l'offre",
            "nb_places":5},
    )

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/comptes/login")
    assert not Offre.objects.exists()

def test_un_etudiant_na_pas_le_droit_de_publier_une_offre(client, entreprise,etudiant):
    client.force_login(etudiant.user)
    response = client.post(
        reverse(
            "stages:publier_offre",
            
        ),
        data={"titre":"ok ok",
            "date_debut":"2026-12-6",
            "date_fin":"2027-12-12",
            "description":"Description de l'offre",
            "nb_places":5},
    )

    assert response.status_code == 403
    assert not Offre.objects.exists()

def test_un_tuteur_publier_une_offre_seulment_pour_son_entreprise(client, tuteur,etudiant):
    client.force_login(tuteur.user)
    response = client.post(
        reverse(
            "stages:publier_offre",
        ),
        data={"titre":"ok ok",
            "date_debut":"2026-12-6",
            "date_fin":"2027-12-12",
            "description":"Description de l'offre",
            "nb_places":5,
            "competences":},
    )

    assert response.status_code == 302
    assert  Offre.objects.exists()