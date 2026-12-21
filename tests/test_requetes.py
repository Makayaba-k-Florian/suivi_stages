import pytest
from django.contrib.auth import get_user_model
from stages.models import Entreprise, Candidature
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre


@pytest.fixture
def monde(db, group_etudiant):
    User = get_user_model()

    # 1. Création des entreprises
    sokode_num = Entreprise.objects.create(
        nom="Sokodé Numérique",
        ville="Sokodé",
        secteur="Informatique",
        contact="contact@sokodenumerique.tg",
    )
    kara_log = Entreprise.objects.create(
        nom="Kara Logiciels",
        ville="Kara",
        secteur="Informatique",
        contact="contact@karalogiciels.tg",
    )
    lome_data = Entreprise.objects.create(
        nom="Lomé Data",
        ville="Lomé",
        secteur="Data",
        contact="contact@lomedata.tg",
    )

    # 2. Création des offres
    offre_django = Offre.objects.create(
        titre="Django",
        date_debut="2027-01-10",
        date_fin="2027-04-10",
        description="Stage de développement Django.",
        nb_places=2,
        entreprise=sokode_num,
    )
    offre_reseau = Offre.objects.create(
        titre="Réseau",
        date_debut="2027-01-10",
        date_fin="2027-04-10",
        description="Stage administration réseau.",
        nb_places=2,
        entreprise=sokode_num,
    )
    offre_python = Offre.objects.create(
        titre="Python",
        date_debut="2027-01-10",
        date_fin="2027-04-10",
        description="Stage développement Python.",
        nb_places=1,
        entreprise=kara_log,
    )

    # 3. Fonction utilitaire pour créer un étudiant et son compte
    def creer_etudiant(prenom, promotion, matricule, sexe="F"):
        username = prenom.lower()
        user = User.objects.create_user(
            username=username,
            password="password123",
            email=f"{username}@example.com",
        )
        group_etudiant.user_set.add(user)
        return Etudiant.objects.create(
            matricule=matricule,
            nom="NOM_" + prenom.upper(),
            prenom=prenom,
            sexe=sexe,
            date_naissance="2004-01-01",
            promotion=promotion,
            user=user,
        )

    afi = creer_etudiant("Afi", "2027", "MAT2027001", sexe="F")
    kodjo = creer_etudiant("Kodjo", "2027", "MAT2027002", sexe="M")
    yawa = creer_etudiant("Yawa", "2027", "MAT2027003", sexe="F")
    essi = creer_etudiant("Essi", "2026", "MAT2026001", sexe="F")

    # 4. Création des candidatures
    candidatures_data = [
        (afi, offre_django, "retenue"),
        (afi, offre_python, "refusée"),
        (kodjo, offre_django, "refusée"),
        (kodjo, offre_python, "retenue"),
        (yawa, offre_django, "refusée"),
        (essi, offre_reseau, "retenue"),
        (essi, offre_python, "déposée"),
    ]

    candidatures = []
    for etudiant, offre, statut in candidatures_data:
        c = Candidature.objects.create(
            date_depot="2026-12-01",
            statut=statut,
            etudiant=etudiant,
            offre=offre,
        )
        candidatures.append(c)

    # On retourne un dictionnaire pour accéder facilement aux objets dans les tests
    return {
        "entreprises": {
            "sokode_num": sokode_num,
            "kara_log": kara_log,
            "lome_data": lome_data,
        },
        "offres": {
            "django": offre_django,
            "reseau": offre_reseau,
            "python": offre_python,
        },
        "etudiants": {
            "afi": afi,
            "kodjo": kodjo,
            "yawa": yawa,
            "essi": essi,
        },
        "candidatures": candidatures,
    }
