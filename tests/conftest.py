from datetime import date, timedelta

from django.conf.locale import en
from django.urls import reverse
import pytest

from stages.models import Entreprise, Candidature, TuteurEntreprise
from stages.models.enseignant_referent import EnseignantReferent
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre


from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission, User

from stages.models.stage import Stage


@pytest.fixture
def group_etudiant(db):
    group_etudiants = Group.objects.create(name="etudiant")
    group_etudiants.permissions.set(
        [Permission.objects.get(codename="add_candidature"),Permission.objects.get(codename="view_convention")]
    )
    return group_etudiants


@pytest.fixture
def group_tuteurs(db):
    group_tuteurs = Group.objects.create(name="tuteurs")
    group_tuteurs.permissions.set(
        [
            Permission.objects.get(codename="change_candidature"),
            Permission.objects.get(codename="add_offre"),
        ]
    )
    return group_tuteurs


@pytest.fixture
def entreprise(db):
    entreprise = Entreprise.objects.create(
        nom="Sokodé numerique",
        ville="Sokodé",
        secteur="informatique",
        contact="cts@gmail.com",
    )

    return entreprise


@pytest.fixture
def entreprise_concurent(db):
    entreprise = Entreprise.objects.create(
        nom="Kara numerique",
        ville="Kara",
        secteur="informatique",
        contact="entreprise_concurent@gmail.com",
    )

    return entreprise


@pytest.fixture
def etudiant(db, group_etudiant):
    user = get_user_model().objects.create_user(
        username="testuser", password="testpassword", email="testuser@example.com"
    )
    et_1 = Etudiant.objects.create(
        matricule="MAT20260xvdfs01",
        nom="DIALLOoo",
        prenom="Mamadouooo",
        sexe="M",
        date_naissance="2000-12-12",
        promotion="2026",
        user=user,
    )
    group_etudiant.user_set.add(user)
    return et_1


@pytest.fixture
def etudiant2(db, group_etudiant):
    user = get_user_model().objects.create_user(
        username="testuser2", password="testpassword2", email="testuser2@example.com"
    )
    et_1 = Etudiant.objects.create(
        matricule="MAT20260xvdfs0dsf1",
        nom="DIALLOosdfo",
        prenom="Mamadouodsfoo",
        sexe="M",
        date_naissance="2000-12-12",
        promotion="2026",
        user=user,
    )
    group_etudiant.user_set.add(user)
    return et_1


@pytest.fixture
def tuteur(entreprise, group_tuteurs):
    user = get_user_model().objects.create_user(
        username="testuser_tuteur",
        password="testpassword",
        email="testuser@example.com",
    )
    tut_1 = TuteurEntreprise.objects.create(
        user=user,
        nom="TRAORE",
        prenom="Ali",
        sexe="M",
        date_naissance="1999-12-12",
        entreprise=entreprise,
    )
    group_tuteurs.user_set.add(user)
    return tut_1


@pytest.fixture
def enseignant(entreprise, group_tuteurs):
    user = get_user_model().objects.create_user(
        username="enseingant",
        password="1234",
        email="enseignant@example.com",
    )
    enseignant = EnseignantReferent.objects.create(
        user=user, nom="AMEDEE", prenom="Jean", sexe="M", date_naissance="2000-12-12"
    )
    return enseignant


@pytest.fixture
def tuteur_concurent(entreprise_concurent, group_tuteurs):
    user = get_user_model().objects.create_user(
        username="tuteur_concurent",
        password="testpassword",
        email="tuteur.concuren@example.com",
    )
    tut_1 = TuteurEntreprise.objects.create(
        user=user,
        nom="TRAORE",
        prenom="Ali",
        sexe="M",
        date_naissance="1999-12-12",
        entreprise=entreprise_concurent,
    )
    group_tuteurs.user_set.add(user)
    return tut_1


@pytest.fixture
def offre1(db, entreprise):
    off_1 = Offre.objects.create(
        titre="Développeur Backend Django",
        date_debut="2027-10-12",
        date_fin="2027-12-12",
        description="Stage sur Sokodé pour concevoir une API REST.",
        nb_places=2,
        entreprise=entreprise,
    )
    return off_1

@pytest.fixture
def offre2(db, entreprise_concurent):
    off_1 = Offre.objects.create(
        titre="Développeur Backend Django",
        date_debut="2027-10-12",
        date_fin="2027-12-12",
        description="Stage sur Sokodé pour concevoir une API REST.",
        nb_places=2,
        entreprise=entreprise_concurent,
    )
    return off_1

@pytest.fixture
def candidature(
    db,
    etudiant,
    offre1,

):
    cand_1 = Candidature.objects.create(date_depot="2026-12-12",
                                         statut="déposée", 
                                         etudiant=etudiant, 
                                         offre=offre1)

    
    return cand_1

@pytest.fixture
def candidature2(
    db,
    etudiant,
    offre2,

):
    cand_1 = Candidature.objects.create(date_depot="2026-12-12",
                                         statut="déposée", 
                                         etudiant=etudiant, 
                                         offre=offre2)

    
    return cand_1

@pytest.fixture
def stage(
    db,
    etudiant,
    enseignant,
    entreprise,
    tuteur,
    candidature

):
    stage = Stage.objects.create(
        sujet="Développement de l'API de gestion locale - Sokodé Tech",
        enseignant=enseignant,
        tuteur=tuteur,
        entreprise=entreprise,
        candidature=candidature,
    )
    stage.etudiants.add(etudiant)
    return stage

@pytest.fixture
def stage2(
    db,
    etudiant,
    enseignant,
    entreprise_concurent,
    tuteur_concurent,
    candidature2

):
    stage = Stage.objects.create(
        sujet="Développement de l'API de gestion locale - Sokodé Tech",
        enseignant=enseignant,
        tuteur=tuteur_concurent,
        entreprise=entreprise_concurent,
        candidature=candidature2,
    )
    stage.etudiants.add(etudiant)
    return stage