"""Aday model havuzu: 7 algoritma ailesi, hiperparametre varyantlarıyla 19 aday.

Bütün skorlar 'yüksek = daha anomalik' yönüne çevrilir.
HBOS/ECOD/COPOD resmî PyOD'dan gelir. PyOD kurulu değilse bu adaylar ATLANIR
(yerel taklit kullanılmaz) ve sonuç dosyasına havuz bilgisi yazılır.
"""
from __future__ import annotations
import warnings
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor, NearestNeighbors
from sklearn.svm import OneClassSVM
from sklearn.decomposition import PCA
from sklearn.preprocessing import RobustScaler

try:
    from pyod.models.hbos import HBOS
    from pyod.models.ecod import ECOD
    from pyod.models.copod import COPOD
    PYOD_VAR = True
except Exception:  # pragma: no cover
    PYOD_VAR = False


class _PCAHata:
    def __init__(self, oran):
        self.oran = oran

    def fit(self, X):
        k = int(np.clip(np.ceil(X.shape[1] * self.oran), 1, min(X.shape) - 1)) if min(X.shape) > 1 else 1
        self.p = PCA(n_components=k, svd_solver="full").fit(X)
        return self

    def skor(self, X):
        return np.mean((X - self.p.inverse_transform(self.p.transform(X))) ** 2, axis=1)


class _KNN:
    """k'ıncı en yakın eğitim komşusuna uzaklık (uzaklık temelli aile)."""
    def __init__(self, k):
        self.k = k

    def fit(self, X):
        self.k_ = min(self.k, len(X) - 1)
        self.nn = NearestNeighbors(n_neighbors=self.k_).fit(X)
        return self

    def skor(self, X):
        d, _ = self.nn.kneighbors(X, n_neighbors=self.k_)
        return d[:, -1]


class _Sklearn:
    """decision_function: yüksek = normal -> eksi ile çevrilir."""
    def __init__(self, yap):
        self.yap = yap

    def fit(self, X):
        self.m = self.yap(len(X)).fit(X)
        return self

    def skor(self, X):
        return -self.m.decision_function(X)


class _PyOD:
    """PyOD decision_function: yüksek = anomalik."""
    def __init__(self, yap):
        self.yap = yap

    def fit(self, X):
        self.m = self.yap().fit(X)
        return self

    def skor(self, X):
        return self.m.decision_function(X)


def havuz(tohum: int):
    """{aday_adı: (aile, kurucu)} — kurucu() uyarlanmamış bir nesne döndürür."""
    H = {}
    for n, ms, mf in [(100, 256, 1.0), (200, 512, 1.0), (100, 256, 0.5)]:
        ad = "iforest_n100" if (n, ms, mf) == (100, 256, 1.0) else f"iforest_n{n}_s{ms}_f{mf}"
        H[ad] = ("IForest", lambda n=n, ms=ms, mf=mf: _Sklearn(
            lambda N: IsolationForest(n_estimators=n, max_samples=min(ms, N), max_features=mf,
                                      random_state=tohum, n_jobs=1)))
    for k in [5, 10, 20, 50]:
        H[f"lof_k{k}"] = ("LOF", lambda k=k: _Sklearn(
            lambda N: LocalOutlierFactor(n_neighbors=min(k, N - 1), novelty=True, n_jobs=1)))
    for nu in [0.01, 0.05, 0.10]:
        H[f"ocsvm_nu{nu}"] = ("OCSVM", lambda nu=nu: _Sklearn(
            lambda N: OneClassSVM(nu=nu, gamma="scale", kernel="rbf", cache_size=500)))
    for o in [0.3, 0.5, 0.8]:
        H[f"pca_{o}"] = ("PCA", lambda o=o: _PCAHata(o))
    for k in [5, 20]:
        H[f"knn_k{k}"] = ("KNN", lambda k=k: _KNN(k))
    if PYOD_VAR:
        for b in [10, 20]:
            H[f"hbos_b{b}"] = ("HBOS", lambda b=b: _PyOD(lambda: HBOS(n_bins=b)))
        H["ecod"] = ("ECOD", lambda: _PyOD(lambda: ECOD()))
        H["copod"] = ("COPOD", lambda: _PyOD(lambda: COPOD()))
    return H


class Uyarlanmis:
    """Ölçekleyici (yalnızca eğitimde öğrenilir) + model."""
    def __init__(self, kurucu, X):
        self.olcek = RobustScaler().fit(X)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.model = kurucu().fit(self.olcek.transform(X))

    def skor(self, X):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            s = np.asarray(self.model.skor(self.olcek.transform(X)), dtype=float).ravel()
        if not np.isfinite(s).all():
            s = np.nan_to_num(s, nan=np.nanmedian(s), posinf=np.nanmax(s[np.isfinite(s)]),
                              neginf=np.nanmin(s[np.isfinite(s)]))
        return s
