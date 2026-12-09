from django.db import models
from .personne import Personne 
from .competence import Competence
from django.conf import settings 


class Etudiant(Personne):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,on_delete=models.PROTECT,
    )
    matricule = models.CharField(max_length=120)
    promotion = models.PositiveSmallIntegerField(
        help_text='2026'
    )
    competences = models.ManyToManyField(
        Competence,related_name="etudiants"
    )

    class Meta(Personne.Meta):

        verbose_name = "etudiant"
        verbose_name_plural = 'etudiants'

    

