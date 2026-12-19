import pytest

from Sante import Sante


def test_sante_initiale_pleine():
    sante = Sante(4)
    assert sante.actuelle == 4
    assert sante.ratio() == 1.0
    assert not sante.est_morte()


def test_subir_degat_retire_un_point():
    sante = Sante(4)
    sante.subir_degat()
    assert sante.actuelle == 3


def test_sante_ne_descend_pas_sous_zero():
    sante = Sante(2)
    sante.subir_degat(10)
    assert sante.actuelle == 0
    assert sante.est_morte()


def test_tuer_met_la_sante_a_zero():
    sante = Sante(4)
    sante.tuer()
    assert sante.est_morte()
