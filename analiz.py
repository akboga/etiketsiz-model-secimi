#!/usr/bin/env python3
"""Sonuçları toplar, seçicileri DONDURULMUŞ kurallarla uygular, istatistik ve şekil üretir.

  python analiz.py                       # sonuclar/
  python analiz.py --cikti sonuclar_hizli

Çıktılar: <cikti>/analiz/*.csv, *.png ve OZET.md
İstatistik: veri seti düzeyinde (tohumlar önce ortalanır; tohumlar bağımsız örnek sayılmaz).
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon, friedmanchisquare, spearmanr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import ayarlar as A
from secim import tum_secimler, SECICILER, ETIKET

# Görsel: beyaz zemin, ince işaretler, gri ızgara; kategori renkleri sabit sırada.
MAVI, TURUNCU, YESIL_MAVI, SARI = "#257de0", "#f47230", "#00b894", "#f2a600"
GRI, METIN, IKINCIL = "#b4b4b4", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#d0d0d0", "axes.labelcolor": METIN,
                     "xtick.color": IKINCIL, "ytick.color": IKINCIL, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 150, "savefig.bbox": "tight"})
Q05 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102,
       10: 3.164, 11: 3.219, 12: 3.268}   # Demšar (2006) Nemenyi q_0.05


def oku(cikti: Path):
    parca = sorted((cikti / "parcalar").glob("*.csv"))
    if not parca and (cikti / "tum_parcalar.csv").exists():
        return pd.read_csv(cikti / "tum_parcalar.csv", dtype={"kosul_deger": str})
    if not parca:
        raise SystemExit(f"{cikti}/parcalar boş. Önce deney_calistir.py")
    return pd.concat([pd.read_csv(p) for p in parca], ignore_index=True)


def bootstrap_ga(fark, n=10000, tohum=0):
    rng = np.random.default_rng(tohum)
    o = rng.choice(fark, size=(n, len(fark)), replace=True).mean(1)
    return np.percentile(o, [2.5, 97.5])


def istatistik(vs: pd.DataFrame, baz="sabit_iforest"):
    """vs: veri x secici ortalama kayıp tablosu."""
    satir = []
    for s in vs.columns:
        if s == baz:
            continue
        d = (vs[s] - vs[baz]).dropna()
        r = dict(secici=ETIKET[s], n_veri=len(d), ort_fark=d.mean(), medyan_fark=d.median(),
                 kazanc=(d < -1e-12).sum(), kayip=(d > 1e-12).sum(), esit=(d.abs() <= 1e-12).sum())
        if len(d) >= 5 and (d.abs() > 1e-12).any():
            w = wilcoxon(d, zero_method="wilcox")
            nz = d[d.abs() > 1e-12]; rk = nz.abs().rank()
            wp, wn = rk[nz > 0].sum(), rk[nz < 0].sum()
            r.update(wilcoxon_p=w.pvalue, rank_biserial=(wp - wn) / (wp + wn))
            lo, hi = bootstrap_ga(d.to_numpy())
            r.update(ga95_alt=lo, ga95_ust=hi)
        satir.append(r)
    return pd.DataFrame(satir)


def friedman(vs: pd.DataFrame):
    vs = vs.dropna()
    if len(vs) < 3:
        return None, None
    rk = vs.rank(axis=1, method="average")      # düşük kayıp = iyi sıra
    st = friedmanchisquare(*[vs[c] for c in vs.columns])
    k, N = vs.shape[1], vs.shape[0]
    cd = Q05.get(k, np.nan) * np.sqrt(k * (k + 1) / (6 * N))
    t = rk.mean().sort_values().rename("ortalama_sira").to_frame()
    t["etiket"] = [ETIKET[i] for i in t.index]
    return t, dict(chi2=st.statistic, p=st.pvalue, k=k, N=N, nemenyi_CD=cd)


def ozet_kayip(sec: pd.DataFrame):
    g = sec.groupby("secici")
    t = pd.DataFrame({"ortalama_kayip": g["kayip"].mean(), "medyan_kayip": g["kayip"].median(),
                      "p90_kayip": g["kayip"].quantile(.9),
                      "yuksek_kayip_orani(>0.10)": g["kayip"].apply(lambda v: (v > .10).mean()),
                      "en_iyiyi_bulma": g["en_iyiyi_buldu"].mean(),
                      "kaçınma_orani": g["kacinma"].mean(), "deney_sayisi": g.size()})
    t = t.reindex([s for s in SECICILER if s in t.index])
    t.index = [ETIKET[i] for i in t.index]
    return t


# ------------------------------------------------------------------ şekiller
def sekil_kayip(t: pd.DataFrame, baslik, dosya):
    t = t.sort_values("ortalama_kayip")
    renk = [MAVI if ("Risk" in i) else (TURUNCU if i == "Sabit IForest" else GRI) for i in t.index]
    fig, ax = plt.subplots(figsize=(6.4, 0.38 * len(t) + 1))
    ax.barh(t.index, t["ortalama_kayip"], color=renk, height=0.6)
    for y, v in enumerate(t["ortalama_kayip"]):
        ax.text(v, y, f" {v:.3f}", va="center", fontsize=8, color=METIN)
    ax.invert_yaxis(); ax.set_xlabel("Ortalama AP seçim kaybı (düşük = iyi)")
    ax.set_title(baslik, loc="left", fontsize=11, color=METIN)
    ax.grid(axis="x", color="#ececec"); ax.set_axisbelow(True)
    fig.savefig(dosya); plt.close(fig)


def sekil_isi(m: pd.DataFrame, baslik, dosya):
    fig, ax = plt.subplots(figsize=(0.9 * m.shape[1] + 2, 0.36 * m.shape[0] + 1.4))
    im = ax.imshow(m.to_numpy(float), cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
    ax.set_xticks(range(m.shape[1]), m.columns, rotation=30, ha="right")
    ax.set_yticks(range(m.shape[0]), m.index)
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m.iat[i, j]
            if np.isfinite(v):
                ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7,
                        color="white" if abs(v) > .6 else METIN)
    fig.colorbar(im, ax=ax, fraction=.03, label="Spearman ρ (gösterge ~ test AP)")
    ax.set_title(baslik, loc="left", fontsize=11)
    fig.savefig(dosya); plt.close(fig)


def sekil_kosul(t: pd.DataFrame, xetiket, baslik, dosya):
    secili = [("sabit_iforest", TURUNCU), ("asoi", YESIL_MAVI), ("risk_min", MAVI), ("kararlilik", SARI)]
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    for s, r in secili:
        if s in t.columns:
            ax.plot(t.index.astype(str), t[s], marker="o", ms=5, lw=2, color=r, label=ETIKET[s])
    ax.set_xlabel(xetiket); ax.set_ylabel("Ortalama seçim kaybı")
    ax.grid(axis="y", color="#ececec"); ax.legend(frameon=False, fontsize=8)
    ax.set_title(baslik, loc="left", fontsize=11)
    fig.savefig(dosya); plt.close(fig)


# ------------------------------------------------------------------ ana akış
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cikti", default=str(Path(__file__).resolve().parent / "sonuclar"))
    a = p.parse_args()
    K = Path(a.cikti); O = K / "analiz"; O.mkdir(parents=True, exist_ok=True)
    df = oku(K)
    md = ["# Deney özeti", "", f"Kaynak: `{K}`  |  aday havuzu: {df['havuz_boyu'].max()} aday, "
          f"PyOD: {bool(df['pyod'].all())}", ""]

    dogal = df[df.kosul == "dogal"]
    if len(dogal):
        sec = tum_secimler(dogal)
        sec.to_csv(O / "secim_kararlari_dogal.csv", index=False)
        # Aday AP tablosu (veri x aday, tohum ortalaması)
        ap = dogal.pivot_table(index="veri", columns="aday", values="AP", aggfunc="mean")
        ap.round(4).to_csv(O / "aday_AP_ortalama.csv")
        aile = dogal.groupby(["veri", "aile"])["AP"].mean().unstack()
        aile.round(4).to_csv(O / "aile_AP_ortalama.csv")
        md += ["## Veri setleri", "", dogal.groupby(["grup", "veri"]).agg(
            tohum=("tohum", "nunique"), egitim_n=("egitim_n", "median"), test_n=("test_n", "median"),
            test_anomali=("test_anomali_denetim", "median")).to_markdown(), ""]

        for grup in ["gelistirme", "dogrulama", "tumu"]:
            s = sec if grup == "tumu" else sec[sec.grup == grup]
            if s.empty:
                continue
            t = ozet_kayip(s); t.round(4).to_csv(O / f"secici_kayip_{grup}.csv")
            sekil_kayip(t, f"Seçicilerin AP kaybı — {grup} ({s.veri.nunique()} veri seti)",
                        O / f"sekil_kayip_{grup}.png")
            vs = s.groupby(["veri", "secici"])["kayip"].mean().unstack()[
                [c for c in SECICILER if c in s.secici.unique()]]
            vs.round(4).to_csv(O / f"veri_x_secici_kayip_{grup}.csv")
            md += [f"## Seçim kaybı — {grup}", "", t.round(4).to_markdown(), ""]
            if vs.shape[0] >= 5:
                st = istatistik(vs); st.round(4).to_csv(O / f"wilcoxon_vs_iforest_{grup}.csv", index=False)
                md += ["Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = seçici − sabit IForest; "
                       "negatif = seçici daha iyi):", "", st.round(4).to_markdown(index=False), ""]
                fr, bilgi = friedman(vs)
                if fr is not None:
                    fr.round(3).to_csv(O / f"friedman_siralar_{grup}.csv")
                    md += [f"Friedman χ²={bilgi['chi2']:.2f}, p={bilgi['p']:.4g}, k={bilgi['k']}, "
                           f"N={bilgi['N']}, Nemenyi CD={bilgi['nemenyi_CD']:.2f}", "",
                           fr.round(3).to_markdown(), ""]
            # aynı kökten setler hariç duyarlılık
            if grup in ("dogrulama", "tumu"):
                s2 = s[~s.veri.isin([d for d, k in A.KOK_GRUBU.items() if d != "annthyroid"])]
                ozet_kayip(s2).round(4).to_csv(O / f"secici_kayip_{grup}_aynikok_haric.csv")

        # Gösterge-başarı ilişkisi: her deneyde adaylar arası Spearman(gösterge, AP)
        gos = {"stability": "Kararlılık S", "perini": "Perini", f"topk_{A.UST_ORAN}": "Üst uyum T",
               "robustness": "Dayanıklılık B", "consensus": "Uzlaşma", f"asoi_{A.UST_ORAN}": "ASOI"}
        rows = []
        for (v, t_), g in dogal.groupby(["veri", "tohum"]):
            for k, ad in gos.items():
                r = spearmanr(g[k], g["AP"]).statistic
                rows.append(dict(veri=v, tohum=t_, gosterge=ad, rho=r))
        kor = pd.DataFrame(rows)
        m = kor.groupby(["veri", "gosterge"])["rho"].mean().unstack()[list(gos.values())]
        sira = [d for d in A.GELISTIRME + A.DOGRULAMA if d in m.index]
        m = m.loc[sira]; m.round(3).to_csv(O / "gosterge_AP_iliskisi.csv")
        sekil_isi(m, "Göstergelerin test AP ile sıra ilişkisi (adaylar arası, tohum ort.)",
                  O / "sekil_gosterge_iliski.png")
        md += ["## Gösterge ~ AP ilişkisi (Spearman, adaylar arası)", "", m.round(3).to_markdown(), ""]
        # Veri özellikleriyle ilişki: gösterge bilgisi anomali oranına/boyuta göre değişiyor mu?
        oz = dogal.groupby("veri").agg(anomali_orani=("test_anomali_orani", "mean")).join(m)
        # Keşifsel analiz (AS1): yerel aile avantajı = yerel/yapısal ailelerin en iyi adayının AP'si
        # − küresel/dağılım ailelerinin en iyi adayının AP'si (tohum ortalaması). Pozitif = veri
        # setinde yerel anomali baskın. Hipotez: avantaj arttıkça gösterge~AP ilişkisi zayıflar.
        yerel = [c for c in ap.columns if c.split("_")[0] in ("lof", "knn", "pca")]
        kuresel = [c for c in ap.columns if c.split("_")[0] in ("iforest", "hbos", "ecod", "copod")]
        oz["yerel_aile_avantaji"] = (ap[yerel].max(axis=1) - ap[kuresel].max(axis=1)).reindex(oz.index)
        oz.round(3).to_csv(O / "gosterge_iliski_veri_ozellikleri.csv")
        hk = []
        for ad in gos.values():
            for kapsam, sub in [("tumu", oz), ("dogrulama", oz.loc[[d for d in oz.index if d in A.DOGRULAMA]])]:
                if len(sub) >= 5:
                    r = spearmanr(sub["yerel_aile_avantaji"], sub[ad])
                    hk.append(dict(gosterge=ad, kapsam=kapsam, n_veri=len(sub), spearman=r.statistic, p=r.pvalue))
        hk = pd.DataFrame(hk)
        hk.round(4).to_csv(O / "hipotez_yerel_avantaj.csv", index=False)
        md += ["## Keşifsel: yerel aile avantajı ~ gösterge bilgisi", "",
               "Negatif ρ = yerel anomali baskınlaştıkça göstergenin doğru modeli gösterme gücü düşüyor.", "",
               hk.round(4).to_markdown(index=False), ""]

        # Üst oran duyarlılığı
        rr = []
        for q in A.UST_ORANLAR_DUYARLILIK:
            sq = tum_secimler(dogal, ust_oran=q)
            for s in ["ust_uyum", "asoi", "risk_min", "risk_min_asoi"]:
                for grup, gg in sq[sq.secici == s].groupby("grup"):
                    rr.append(dict(ust_oran=q, secici=ETIKET[s], grup=grup, ort_kayip=gg.kayip.mean()))
        dq = pd.DataFrame(rr).pivot_table(index=["grup", "secici"], columns="ust_oran", values="ort_kayip")
        dq.round(4).to_csv(O / "ust_oran_duyarlilik.csv")
        md += [f"## Üst oran duyarlılığı (dondurulmuş değer: {A.UST_ORAN})", "", dq.round(4).to_markdown(), ""]

    kosullar = [("kontaminasyon_dengeli", "Eğitim kontaminasyon oranı", None),
                ("ilgisiz", "İlgisiz özellik oranı (× özellik sayısı)", None),
                ("boyut", "Eğitim örnek sayısı", None),
                # Küçük setlerde büyük n uygulanamadığı için ≤1.000 alt kümesi ayrıca raporlanır
                ("boyut", "Eğitim örnek sayısı (≤ 1.000)", 1000)]
    for kosul, xe, ust in kosullar:
        d = df[df.kosul == kosul]
        if ust is not None:
            d = d[d["kosul_deger"].astype(float) <= ust]
        if d.empty:
            continue
        # Yalnızca bütün düzeyleri bulunan veri setleri (düzeyler arası adil karşılaştırma)
        duzey = d["kosul_deger"].nunique()
        tam = d.groupby("veri")["kosul_deger"].nunique()
        tam = tam[tam == duzey].index
        disari = sorted(set(d.veri) - set(tam))
        d = d[d.veri.isin(tam)]
        md += [f"*{kosul}: {len(tam)} veri seti bütün düzeylerde var"
               + (f"; dışarıda: {', '.join(disari)}*" if disari else "*"), ""]
        sec = tum_secimler(d)
        ek = f"_le{ust}" if ust is not None else ""
        sec.to_csv(O / f"secim_kararlari_{kosul}{ek}.csv", index=False)
        t = (sec.groupby(["kosul_deger", "veri", "secici"])["kayip"].mean()
             .groupby(["kosul_deger", "secici"]).mean().unstack())
        t.index = t.index.astype(float); t = t.sort_index()
        t.round(4).to_csv(O / f"kosul_{kosul}{ek}_kayip.csv")
        sekil_kosul(t, xe, f"Seçim kaybı — {kosul}{ek}", O / f"sekil_kosul_{kosul}{ek}.png")
        apd = d.groupby(["kosul_deger", "veri", "aile"])["AP"].mean().groupby(["kosul_deger", "aile"]).mean().unstack()
        apd.index = apd.index.astype(float); apd = apd.sort_index()
        apd.round(4).to_csv(O / f"kosul_{kosul}{ek}_aile_AP.csv")
        md += [f"## Koşul: {kosul}{ek}", "", "Seçim kaybı (veri setleri üzerinden ortalama):", "",
               t.round(4).to_markdown(), "", "Aile ortalama AP:", "", apd.round(4).to_markdown(), ""]
    uyg = K / "uygulanamayan_kosullar.csv"
    if uyg.exists():
        u = pd.read_csv(uyg).drop_duplicates()
        u = u[u.kosul != "kontaminasyon"]     # eski (dengesiz) tasarımın kayıtları
        if len(u):
            md += ["## Uygulanamayan koşullar", "", u.to_markdown(index=False)]
    (O / "OZET.md").write_text("\n".join(md), "utf8")
    print("Analiz tamam ->", O)


if __name__ == "__main__":
    main()
