from django.db import models
from .personne import Personne
from django.conf import settings
from .entreprise import Entreprise



class TuteurEntreprise(Personne):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,on_delete=models.PROTECT,
    )

    entreprise = models.ForeignKey(
        Entreprise,on_delete=models.PROTECT,
        related_name="tuteurs"
    )

    class Meta(Personne.Meta):

        pass
    
    
