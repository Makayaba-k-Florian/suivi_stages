from datetime import date
from django.db import models
from .stage import Stage

def generer_numero_convention():
    return Convention.generer_numero()

class Convention(models.Model):
    @classmethod
    def generer_numero(cls):
        annee = date.today().year
        prefixe = f"CONV-{annee}-"
        
        derniere_convention = (
            cls.objects.filter(numero__startswith=prefixe)
            .order_by("numero")
            .last()
        )

        if derniere_convention:
            dernier_num = int(derniere_convention.numero.split("-")[-1])
            nouveau_num = dernier_num + 1
        else:
            nouveau_num = 1

        return f"{prefixe}{nouveau_num:03d}"

    
    numero = models.CharField(max_length=20, 
                              unique=True,
                              editable=False,
                                default=generer_numero_convention)
    date_fin = models.DateField(null=True)
    stage = models.OneToOneField(
        Stage,
        on_delete=models.PROTECT,null=True
    )

    class Meta:
        verbose_name = "convention"
        verbose_name_plural = "conventions"



    def save(self, *args, **kwargs):
        if self.pk:
            ancien = Convention.objects.get(pk=self.pk)
            self.numero = ancien.numero
        super().save(*args, **kwargs)

    def __str__(self):
        return self.numero
