from boletim.calculos import calcular_media
import pytest 

@pytest.mark.parametrize("notas, resultado",
                         [
                             ([10,5,3], 6.0),
                             ([5.5,6.3,8.2], 6.7),
                             ([6,5.5,2], 4.5),
                             ([8], 8.0),
                             ([1,10,8,5.5,3,7,6.7,7.6,3], 5.9),
                             ([0,0,0], 0.0),
                             ([10,10,10], 10.0)
                         ],
                         ids=[
                             "3 notas inteiras",
                             "3 notas decimais",
                             "nota intera e decimais",
                             "apenas 1 nota",
                             "varias notas",
                             "menor nota",
                             "maior nota"
                         ])

def test_boletim_happy_patch(notas, resultado):
    assert calcular_media(notas) == resultado