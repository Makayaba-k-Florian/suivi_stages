
from stages.models.convention import Convention
from datetime import datetime, date
from unittest.mock import patch

def test_les_numero_des_conventions_se_suivent(db,stage,stage2):

    conv = Convention.objects.create(stage=stage)
    conv2 = Convention.objects.create(stage=stage2)
    assert conv.numero == "CONV-" + str(date.today().year) + "-001"
    assert conv2.numero == "CONV-" + str(date.today().year) + "-002"


def test_la_premiere_convention_de_2028_est_conv_2028_001(stage):
    with patch("stages.models.convention.date") as mock_date:
        mock_date.today.return_value = date(2028, 1, 1)
        
        conv = Convention(stage=stage)
        
        assert conv.numero == "CONV-2028-001"


def test_reenregistrer_une_convention_ne_change_pas_son_numero(db, stage, stage2):
    conv1 = Convention.objects.create(stage=stage)
    numero_initial = conv1.numero

    Convention.objects.create(stage=stage2)

    conv1.date_fin = date(2026, 12, 31)
    conv1.save()

    conv1.refresh_from_db()
    assert conv1.numero == numero_initial

    conv1.numero = "CONV-9999-999"
    conv1.save()
    conv1.refresh_from_db()
    assert conv1.numero == numero_initial

def test_numero_apres_suppression_d_une_convention_intermediaire(db,):
    with patch("stages.models.convention.date") as mock_date:
        mock_date.today.return_value = date(2027, 5, 10)

        conventions = []
        for _ in range(5):

            conv = Convention.objects.create()
            conventions.append(conv)

        assert conventions[2].numero == "CONV-2027-003"
        assert conventions[4].numero == "CONV-2027-005"

        conventions[2].delete()

        sixieme_conv = Convention.objects.create()

        assert sixieme_conv.numero == "CONV-2027-006"