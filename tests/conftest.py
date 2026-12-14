from django.conf.locale import en
from django.urls import reverse
import pytest

from stages.models import Entreprise, Candidature,TuteurEntreprise
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre


from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group,Permission,User



@pytest.fixture
def group_etudiant(db):
   group_etudiants = Group.objects.create(name="etudiant")
   group_etudiants.permissions.set(
       [Permission.objects.get(codename='add_candidature')]
   )
   return group_etudiants

@pytest.fixture
def group_tuteurs(db):
   group_tuteurs = Group.objects.create(name="tuteurs")
   group_tuteurs.permissions.set(
       [Permission.objects.get(codename='change_candidature'),Permission.objects.get(codename='add_offre')]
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
def etudiant(db,group_etudiant):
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
def etudiant2(db,group_etudiant):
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
def tuteur(entreprise,group_tuteurs):
    user = get_user_model().objects.create_user(
        username="testuser_tuteur", password="testpassword", email="testuser@example.com"
    )
    tut_1 = TuteurEntreprise.objects.create(
        user=user,
        nom="TRAORE",
        prenom="Ali",
        sexe="M",
        date_naissance='1999-12-12',
        entreprise=entreprise,
    )
    group_tuteurs.user_set.add(user)
    return tut_1

@pytest.fixture
def tuteur_concurent(entreprise_concurent,group_tuteurs):
    user = get_user_model().objects.create_user(
        username="tuteur_concurent", password="testpassword", email="tuteur.concuren@example.com"
    )
    tut_1 = TuteurEntreprise.objects.create(
        user=user,
        nom="TRAORE",
        prenom="Ali",
        sexe="M",
        date_naissance='1999-12-12',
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

