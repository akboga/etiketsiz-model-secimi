"""Etiket gerektirmeyen güvenilirlik göstergeleri. Hiçbir fonksiyon y almaz."""
from __future__ import annotations
from functools import lru_cache
import numpy as np
from scipy.stats import spearmanr, rankdata, beta as beta_dagilim
from scipy.optimize import minimize_scalar


def _sp01(a, b):
    r = spearmanr(a, b).statistic
    return float(np.clip((1 + r) / 2, 0, 1)) if np.isfinite(r) else 0.5


def kararlilik(tekrarlar):
    """S: tekrar skorları arasındaki ortalama Spearman, [0,1]'e taşınmış (Eş. 3.1)."""
    v = [_sp01(tekrarlar[i], tekrarlar[j])
         for i in range(len(tekrarlar)) for j in range(i + 1, len(tekrarlar))]
    return float(np.mean(v))


def _ust(s, k):
    return np.argsort(s, kind="stable")[-k:]


def ust_uyum(tekrarlar, oran):
    """T: üst %oran kümelerinin ortalama Jaccard benzerliği (Eş. 3.2)."""
    k = max(1, int(np.ceil(oran * len(tekrarlar[0]))))
    v = []
    for i in range(len(tekrarlar)):
        for j in range(i + 1, len(tekrarlar)):
            a, b = _ust(tekrarlar[i], k), _ust(tekrarlar[j], k)
            ks = len(np.intersect1d(a, b, assume_unique=True))
            v.append(ks / (2 * k - ks))
    return float(np.mean(v))


def dayaniklilik(s0, s_gurultu):
    """B: gürültü eklenmiş kalibrasyonla sıra korunumu (Eş. 3.3)."""
    return _sp01(s0, s_gurultu)


@lru_cache(maxsize=64)
def _perini_beta(gamma, psi):
    """Mod = 1-gamma ve [1-2gamma,1] aralığında psi kütle koşuluyla Beta(a,b)."""
    def b_of(a):
        return (gamma * a - 2 * gamma + 1) / (1 - gamma)

    def kayip(a):
        b = b_of(a)
        if b < 1:
            return 1e6
        return ((1 - psi) - beta_dagilim.cdf(1 - 2 * gamma, a, b)) ** 2

    r = minimize_scalar(kayip, bounds=(1.0, 1e4), method="bounded")
    return float(r.x), float(b_of(r.x))


def perini_kararlilik(tekrarlar, gamma, psi=0.75):
    """Perini, Galvin ve Vercruyssen (2020) sıralama kararlılığı.

    S_x = 1 - std(r~_x) * w(r~_x) / Z ;  w = Beta(a,b) kütlesi [min r~, max r~] aralığında.
    gamma gerçek anomali oranı değil, sabit tahmini üst oran (UST_ORAN) olarak verilir.
    """
    R = np.vstack([rankdata(t, method="average") / len(t) for t in tekrarlar])  # I x n
    n = R.shape[1]
    a, b = _perini_beta(round(float(gamma), 6), float(psi))
    w = beta_dagilim.cdf(R.max(0), a, b) - beta_dagilim.cdf(R.min(0), a, b)
    Z = np.sqrt((n + 1) * (n - 1) / (12 * n * n))
    Sx = 1 - R.std(0) * w / Z
    return float(np.clip(Sx.mean(), 0, 1))


def asoi(Xk, yhat, alfa=0.5314):
    """ASOI (Mahmud vd., 2026); yayımlanmış asoi.py ile aynı tanım, normalize=False.
    Xk: eğitimde uyarlanmış ölçekleyiciden geçmiş kalibrasyon verisi.
    yhat: TAHMİNİ anomali grupları (üst %oran), gerçek etiket değildir."""
    yhat = np.asarray(yhat, dtype=np.int8)
    N, An = Xk[yhat == 0], Xk[yhat == 1]
    if len(N) == 0 or len(An) == 0:
        return np.nan
    C = N.mean(0)
    S = np.mean(np.linalg.norm(An - C, axis=1))
    D = np.linalg.norm(An.max(0) - N.min(0))
    Sn = S / D if D > 0 else 0.0
    om = max(1, int(np.ceil(2 * len(Xk) ** (1 / 3))))
    h = []
    for j in range(Xk.shape[1]):
        lo, hi = Xk[:, j].min(), Xk[:, j].max()
        if lo == hi:
            h.append(0.0)
            continue
        kenar = np.linspace(lo, hi, om + 1)
        pa = np.histogram(An[:, j], kenar)[0] / len(An)
        pn = np.histogram(N[:, j], kenar)[0] / len(N)
        h.append(np.sqrt(np.sum((np.sqrt(pa) - np.sqrt(pn)) ** 2)) / np.sqrt(2))
    return float(alfa * Sn + (1 - alfa) * np.mean(h))


def uzlasma(skorlar: dict, aileler: dict):
    """Aile dengeli uzlaşma: bir adayın diğer AİLELERİN adaylarıyla ortalama Spearman'ı.
    Çok varyantlı ailelerin uzlaşmayı yapay olarak şişirmesi böylece önlenir."""
    adlar = list(skorlar)
    rk = {a: rankdata(skorlar[a]) for a in adlar}
    out = {}
    for a in adlar:
        aile_ort = {}
        for b in adlar:
            if aileler[b] == aileler[a]:
                continue
            aile_ort.setdefault(aileler[b], []).append(_sp01(rk[a], rk[b]))
        out[a] = float(np.mean([np.mean(v) for v in aile_ort.values()])) if aile_ort else 0.5
    return out
