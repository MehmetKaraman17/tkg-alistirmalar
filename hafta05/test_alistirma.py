
import pytest

from alistirma import indirim_orani, sepet_toplami, en_pahali_urun


# İndirim oranı testleri
@pytest.mark.parametrize("tutar, beklenen", [
    (0, 0),
    (99, 0),
    (100, 5),
    (499, 5),
    (500, 10),
    (999, 10),
    (1000, 15),
    (1500, 15),
])
def test_indirim_orani(tutar, beklenen):
    assert indirim_orani(tutar) == beklenen


def test_indirim_negatif():
    with pytest.raises(ValueError):
        indirim_orani(-1)


# Sepet toplamı testleri
def test_sepet_toplami():
    sepet = [
        {"urun": "çay", "fiyat": 20, "adet": 2},
        {"urun": "simit", "fiyat": 15, "adet": 3},
        {"urun": "tost", "fiyat": 60, "adet": 1},
    ]
    assert sepet_toplami(sepet) == 145


def test_bos_sepet():
    assert sepet_toplami([]) == 0


@pytest.mark.parametrize("adet", [0, -1])
def test_gecersiz_adet(adet):
    sepet = [{"urun": "çay", "fiyat": 20, "adet": adet}]
    with pytest.raises(ValueError):
        sepet_toplami(sepet)


# En pahalı ürün testleri
def test_en_pahali_urun():
    sepet = [
        {"urun": "çay", "fiyat": 20, "adet": 2},
        {"urun": "tost", "fiyat": 60, "adet": 1},
        {"urun": "kahve", "fiyat": 40, "adet": 2},
    ]
    assert en_pahali_urun(sepet) == "tost"


def test_esit_fiyat():
    sepet = [
        {"urun": "tost", "fiyat": 60, "adet": 1},
        {"urun": "kahve", "fiyat": 60, "adet": 2},
    ]
    assert en_pahali_urun(sepet) == "tost"


def test_bos_sepet_en_pahali():
    assert en_pahali_urun([]) is None


def test_tek_urun():
    sepet = [{"urun": "simit", "fiyat": 15, "adet": 1}]
    assert en_pahali_urun(sepet) == "simit"
