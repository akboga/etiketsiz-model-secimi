#!/usr/bin/env python3
"""Topluluk seçicisi — ADIM 2: seçicilerin ilk K adayını birleştir ve değerlendir.

Topluluk seçicisi (ek protokol, topluluk_ayarlar.py):
  Adaylar etiketsiz uzlaşma göstergesine göre sıralanır; ilk K = 3 adayın test skorları
  sıra yüzdeliğine çevrilir ve ortalaması alınır. Etiket yalnızca AP hesabında kullanılır.

Bağlam için ayrıca raporlananlar (seçici sayılmaz):
  tek        : her seçicinin seçtiği tek model (ana deneydeki kural, secim.py)
  top3       : her seçicinin sıralamasındaki ilk 3 adayın sıra ortalaması
  top3_aile  : her aileden en fazla 1 aday alınarak ilk 3 adayın sıra ortalaması
  top19      : 19 adayın hepsinin sıra ortalaması (tam topluluk)

Seçim kaybı = o deneydeki en iyi TEK adayın AP'si − yöntemin AP'si. Topluluk en iyi tek
adayı geçebildiği için kayıp negatif olabilir (negatif = daha iyi).

Kullanım:  python topluluk_analiz.py
Girdi : sonuclar/parcalar/*.csv  ve  sonuclar/topluluk_skorlar_v2/*.npz
Çıktı : sonuclar/analiz_topluluk/ (CSV'ler, OZET_TOPLULUK.md, şekiller)
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata, wilcoxon
from sklearn.metrics import average_precision_score

import ayarlar as A
import topluluk_ayarlar as T
from secim import secimleri_hesapla, _yuzdelik, SECICILER, ETIKET

KLASOR = Path(__file__).resolve().parent
SKOR_KLASORU = "topluluk_skorlar_v2"
UO = A.UST_ORAN
GOSTERGE = {"kararlilik": ["stability"], "perini": ["perini"], "ust_uyum": [f"topk_{UO}"],
            "dayaniklilik": ["robustness"], "uzlasma": ["consensus"], "asoi": [f"asoi_{UO}"],
            "risk_min": ["stability", f"topk_{UO}", "robustness"],
            "risk_min_asoi": ["stability", f"topk_{UO}", "robustness", f"asoi_{UO}"]}
YONTEM_ETIKET = {"tek": "Tek model", "top3": "İlk 3 (sıra ort.)", "top3_aile": "İlk 3, farklı aile",
                 "top19": "19 adayın sıra ort.", "topluluk": "Topluluk seçicisi"}
TOPLULUK = "topluluk"          # ana tablolarda topluluk seçicisinin adı
SECICILER_T = SECICILER + [TOPLULUK]
ETIKET_T = {**ETIKET, TOPLULUK: "Topluluk seçicisi (uzlaşma, ilk 3)", "tam_topluluk": "Tam topluluk (19 aday)"}


# ----------------------------------------------------------------------------- yardımcılar
def siralama(g: pd.DataFrame, secici: str, tohum: int) -> list[str]:
    """Seçicinin adayları en iyiden en kötüye dizişi (yalnızca etiketsiz sütunlar)."""
    adaylar = g["aday"].tolist()
    if secici == "sabit_iforest":
        ifo = [a for a in adaylar if a.startswith("iforest")]
        ifo.sort(key=lambda a: a != A.VARSAYILAN_MODEL)
        return ifo + [a for a in adaylar if a not in ifo]
    if secici == "rastgele":
        rng = np.random.default_rng(20_000 + int(tohum))
        return [adaylar[i] for i in rng.permutation(len(adaylar))]
    kol = GOSTERGE[secici]
    if len(kol) == 1:
        v = g[kol[0]].to_numpy(float)
        v = np.where(np.isfinite(v), v, -np.inf)
    else:   # risk kuralı: sıra yüzdeliklerinin minimumu (secim._risk ile aynı Q)
        v = np.min(np.vstack([_yuzdelik(g[k]) for k in kol]), axis=0)
    sira = np.argsort(-v, kind="stable")
    return [adaylar[i] for i in sira]


def ilk_k(sira, aile, k, cesitli):
    if not cesitli:
        return sira[:k]
    sec, goruldu = [], set()
    for a in sira:
        if aile[a] not in goruldu:
            sec.append(a); goruldu.add(aile[a])
        if len(sec) == k:
            break
    return sec


def topluluk_ap(secilen, idx, R, y):
    return float(average_precision_score(y, R[[idx[a] for a in secilen]].mean(axis=0)))


def deney(g: pd.DataFrame, z) -> list[dict]:
    g = g.reset_index(drop=True)
    tohum = int(g["tohum"].iloc[0])
    adlar = list(z["aday"])
    if set(g["aday"]) != set(adlar):
        raise ValueError(f"aday listesi uyuşmuyor: {set(g['aday']) ^ set(adlar)}")
    S, y = z["skor"].astype(float), z["y"]
    R = np.vstack([rankdata(s) / len(s) for s in S])   # sıra yüzdeliği
    idx = {a: i for i, a in enumerate(adlar)}
    aile = dict(zip(g["aday"], g["aile"]))
    oracle = float(g["AP"].max())
    tek = {r["secici"]: r for r in secimleri_hesapla(g, UO, tohum=tohum)}
    out = []
    for s in SECICILER:
        out.append(dict(secici=s, yontem="tek", secilenler=tek[s]["secilen"],
                        AP=tek[s]["secilen_AP"], oracle_AP=oracle))
        sira = siralama(g, s, tohum)
        for y_ad, ces in [("top3", False), ("top3_aile", True)]:
            if s == "sabit_iforest" and ces:
                continue   # sabit kural tek aileye bakar; çeşitli sürümü tanımsız
            sec = ilk_k(sira, aile, 3, ces)
            out.append(dict(secici=s, yontem=y_ad, secilenler="+".join(sec),
                            AP=topluluk_ap(sec, idx, R, y), oracle_AP=oracle))
    # Ek protokoldeki topluluk seçicisi
    sec = ilk_k(siralama(g, T.TOPLULUK_SIRALAMA, tohum), aile, T.TOPLULUK_K, T.TOPLULUK_AILE_KISITI)
    out.append(dict(secici=TOPLULUK, yontem="topluluk", secilenler="+".join(sec),
                    AP=topluluk_ap(sec, idx, R, y), oracle_AP=oracle))
    out.append(dict(secici="tam_topluluk", yontem="top19", secilenler="hepsi",
                    AP=topluluk_ap(adlar, idx, R, y), oracle_AP=oracle))
    for r in out:
        r["kayip"] = r["oracle_AP"] - r["AP"]
        r["en_iyiyi_gecti"] = float(r["kayip"] < -1e-12)
        r["en_iyiyi_buldu"] = float(abs(r["kayip"]) <= 1e-12)
    return out


def protokol_durumu() -> str:
    f = KLASOR / "topluluk_protokol.json"
    if not f.exists():
        return "UYARI: topluluk_protokol.json yok — ek protokol dondurulmadan çalıştırıldı."
    kayit = json.loads(f.read_text("utf8"))
    degisen = [d for d, h in kayit["sha256"].items()
               if hashlib.sha256((KLASOR / d).read_bytes()).hexdigest() != h]
    if degisen:
        return "UYARI: dondurmadan sonra değişen dosyalar: " + ", ".join(degisen)
    return (f"Ek protokol {kayit['dondurma_zamani_utc']} (UTC) tarihinde donduruldu; dosyalar "
            f"değişmedi. Ana protokol değişmedi: {kayit.get('ana_protokol_degismedi')}.")


# ----------------------------------------------------------------------------- özetler
def ozet(d: pd.DataFrame) -> pd.DataFrame:
    t = d.groupby(["secici", "yontem"]).agg(
        ortalama_kayip=("kayip", "mean"), medyan_kayip=("kayip", "median"),
        p90_kayip=("kayip", lambda x: x.quantile(0.9)),
        en_iyiyi_bulma=("en_iyiyi_buldu", "mean"),
        en_iyiyi_gecme_orani=("en_iyiyi_gecti", "mean"), deney=("kayip", "size")).reset_index()
    t["sira"] = t["secici"].map({s: i for i, s in enumerate(SECICILER_T + ["tam_topluluk"])})
    return t.sort_values(["sira", "yontem"]).drop(columns="sira")


def wilcoxon_p(f):
    f = f.dropna()
    if len(f) < 2 or not (f != 0).any():
        return 1.0
    try:
        return float(wilcoxon(f).pvalue)
    except ValueError:
        return np.nan


def karsilastir(d: pd.DataFrame, baz=("sabit_iforest", "tek")) -> pd.DataFrame:
    """Veri seti düzeyinde eşleştirilmiş Wilcoxon: yöntem − sabit IForest (tek)."""
    v = d.groupby(["veri", "secici", "yontem"])["kayip"].mean().unstack(["secici", "yontem"])
    b = v[baz]
    sat = []
    for k in v.columns:
        if k == baz:
            continue
        f = (v[k] - b).dropna()
        sat.append(dict(secici=k[0], yontem=k[1], n_veri=len(f), ort_fark=f.mean(),
                        medyan_fark=f.median(), kazanc=int((f < 0).sum()), kayip=int((f > 0).sum()),
                        wilcoxon_p=wilcoxon_p(f)))
    return pd.DataFrame(sat).sort_values("ort_fark")


def secici_tablosu(d: pd.DataFrame) -> pd.DataFrame:
    """Ana tablo: 10 seçici (tek model) + topluluk seçicisi + tam topluluk."""
    m = d[(d.yontem == "tek") | d.secici.isin([TOPLULUK, "tam_topluluk"])]
    t = m.groupby("secici").agg(ortalama_kayip=("kayip", "mean"), medyan_kayip=("kayip", "median"),
                                en_iyiyi_bulma=("en_iyiyi_buldu", "mean"), deney=("kayip", "size"))
    v = m.groupby(["veri", "secici"])["kayip"].mean().unstack()
    t["wilcoxon_p_vs_iforest"] = [np.nan if s == "sabit_iforest" else
                                  wilcoxon_p(v[s] - v["sabit_iforest"]) for s in t.index]
    t["kazanc_veri"] = [int(((v[s] - v["sabit_iforest"]) < 0).sum()) for s in t.index]
    t["kayip_veri"] = [int(((v[s] - v["sabit_iforest"]) > 0).sum()) for s in t.index]
    t = t.reindex([s for s in SECICILER_T + ["tam_topluluk"] if s in t.index])
    t.index = [ETIKET_T[s] for s in t.index]
    return t


def tablo(df: pd.DataFrame, index=False) -> str:
    return df.to_markdown(index=index, floatfmt=".4f")


def adlandir(df):
    df = df.copy()
    df["secici"] = df["secici"].map(lambda s: ETIKET_T.get(s, s))
    df["yontem"] = df["yontem"].map(lambda y: YONTEM_ETIKET.get(y, y))
    return df


# ----------------------------------------------------------------------------- şekiller
def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def sekil_dogal(t: pd.DataFrame, dosya: Path):
    plt = _plt()
    p = t[t.yontem.isin(["tek", "top3", "top3_aile"])].pivot(index="secici", columns="yontem",
                                                              values="ortalama_kayip")
    p = p.reindex([s for s in SECICILER if s in p.index])
    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(p)); w = 0.27
    renk = {"tek": "#4A5568", "top3": "#1F5FBF", "top3_aile": "#B5501A"}
    for i, y_ad in enumerate(["tek", "top3", "top3_aile"]):
        if y_ad in p:
            ax.bar(x + (i - 1) * w, p[y_ad], w, label=YONTEM_ETIKET[y_ad], color=renk[y_ad])
    for s, ls in [(TOPLULUK, "-"), ("tam_topluluk", "--")]:
        v = t[t.secici == s]["ortalama_kayip"]
        if len(v):
            ax.axhline(float(v.iloc[0]), ls=ls, color="#14213D", lw=1, label=ETIKET_T[s])
    ax.set_xticks(x); ax.set_xticklabels([ETIKET[s] for s in p.index], rotation=30, ha="right")
    ax.set_ylabel("Ortalama seçim kaybı (düşük = iyi)")
    ax.legend(frameon=False, fontsize=9); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(dosya, dpi=200); plt.close(fig)


def sekil_kosul(t: pd.DataFrame, xetiket, dosya: Path):
    plt = _plt()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for s, renk, ls in [("sabit_iforest", "#4A5568", "-"), (TOPLULUK, "#1F5FBF", "-"),
                        ("uzlasma", "#7A8B99", "--"), ("risk_min_asoi", "#B5501A", "--"),
                        ("tam_topluluk", "#14213D", ":")]:
        if s in t:
            ax.plot(t.index, t[s], marker="o", ms=5, lw=2, ls=ls, color=renk, label=ETIKET_T[s])
    ax.set_xlabel(xetiket); ax.set_ylabel("Ortalama seçim kaybı (düşük = iyi)")
    ax.legend(frameon=False, fontsize=9); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(dosya, dpi=200); plt.close(fig)


# ----------------------------------------------------------------------------- ana akış
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cikti", default=str(KLASOR / "sonuclar"))
    a = p.parse_args()
    c = Path(a.cikti)
    hedef = c / "analiz_topluluk"; hedef.mkdir(parents=True, exist_ok=True)

    satirlar, eksik = [], 0
    for f in sorted((c / "parcalar").glob("*.csv")):
        npz = c / SKOR_KLASORU / f"{f.stem}.npz"
        if not npz.exists():
            eksik += 1; continue
        g = pd.read_csv(f, dtype={"kosul_deger": str})
        if g["AP"].isna().all():
            continue
        z = np.load(npz, allow_pickle=False)
        ilk = g.iloc[0]
        for r in deney(g, z):
            r.update(veri=ilk["veri"], grup=ilk["grup"], kosul=ilk["kosul"],
                     kosul_deger=str(ilk["kosul_deger"]), tohum=int(ilk["tohum"]))
            satirlar.append(r)
    if eksik:
        print(f"UYARI: {eksik} parçanın skor dosyası yok. Önce: python topluluk_skor.py")
    d = pd.DataFrame(satirlar)
    if d.empty:
        raise SystemExit("Analiz edilecek deney yok.")
    d.to_csv(hedef / "topluluk_kararlari.csv", index=False)

    durum = protokol_durumu()
    md = ["# Topluluk seçicisi analizi", "", f"**Protokol durumu:** {durum}", "",
          f"Topluluk seçicisi: adaylar `{T.TOPLULUK_SIRALAMA}` göstergesine göre sıralanır, ilk "
          f"{T.TOPLULUK_K} adayın test skorlarının sıra yüzdelikleri ortalanır "
          f"(aile kısıtı: {T.TOPLULUK_AILE_KISITI}).", "",
          "Kayıp = en iyi tek adayın AP'si − yöntemin AP'si. Negatif kayıp, topluluğun o deneydeki "
          "en iyi tek modeli geçtiği anlamına gelir.", ""]
    if eksik:
        md += [f"**UYARI:** {eksik} parçanın skor dosyası eksik.", ""]

    # ---------------- doğal koşul
    dd = d[d.kosul == "dogal"]
    for grup in ["gelistirme", "dogrulama", "tumu"]:
        dg = dd if grup == "tumu" else dd[dd.grup == grup]
        if dg.empty:
            continue
        st = secici_tablosu(dg); st.to_csv(hedef / f"secici_tablosu_dogal_{grup}.csv")
        t = ozet(dg); t.to_csv(hedef / f"ozet_{grup}.csv", index=False)
        w = karsilastir(dg); w.to_csv(hedef / f"wilcoxon_vs_iforest_{grup}.csv", index=False)
        md += [f"## Doğal koşul — {grup} ({dg.veri.nunique()} veri seti, "
               f"{dg.drop_duplicates(['veri', 'tohum']).shape[0]} deney)", "",
               "Seçiciler (Wilcoxon: veri seti düzeyinde, sabit IForest'a karşı):", "",
               tablo(st.reset_index().rename(columns={"index": "secici"})), "",
               "Bütün topluluk biçimleri:", "", tablo(adlandir(t)), "",
               "Veri seti düzeyinde eşleştirilmiş karşılaştırma (fark = yöntem − sabit IForest; "
               "negatif = yöntem daha iyi):", "", tablo(adlandir(w)), ""]
        if grup == "dogrulama":
            sekil_dogal(t, hedef / "sekil_topluluk_dogrulama.png")

    # ---------------- kontrollü koşullar (analiz.py ile aynı kapsam kuralları)
    kosullar = [("kontaminasyon_dengeli", "Eğitim kontaminasyon oranı", None),
                ("ilgisiz", "İlgisiz özellik oranı (× özellik sayısı)", None),
                ("boyut", "Eğitim örnek sayısı", None),
                ("boyut", "Eğitim örnek sayısı (≤ 1.000)", 1000)]
    ana = d[(d.yontem == "tek") | d.secici.isin([TOPLULUK, "tam_topluluk"])]
    for kosul, xe, ust in kosullar:
        k = ana[ana.kosul == kosul]
        if ust is not None:
            k = k[k["kosul_deger"].astype(float) <= ust]
        if k.empty:
            continue
        duzey = k["kosul_deger"].nunique()
        tam = k.groupby("veri")["kosul_deger"].nunique()
        tam = tam[tam == duzey].index
        k = k[k.veri.isin(tam)]
        if k.empty:
            continue
        ek = f"_le{ust}" if ust is not None else ""
        v = k.groupby(["kosul_deger", "veri", "secici"])["kayip"].mean()
        t = v.groupby(["kosul_deger", "secici"]).mean().unstack()
        t.index = t.index.astype(float); t = t.sort_index()
        t = t[[s for s in SECICILER_T + ["tam_topluluk"] if s in t]]
        t.round(4).to_csv(hedef / f"kosul_{kosul}{ek}_kayip.csv")
        vv = v.unstack("secici")
        wt = []
        for deger, sub in vv.groupby(level="kosul_deger"):
            f = sub[TOPLULUK] - sub["sabit_iforest"]
            wt.append(dict(kosul_deger=float(deger), n_veri=f.notna().sum(), ort_fark=f.mean(),
                           kazanc=int((f < 0).sum()), kayip=int((f > 0).sum()), wilcoxon_p=wilcoxon_p(f)))
        wt = pd.DataFrame(wt, columns=["kosul_deger", "n_veri", "ort_fark", "kazanc", "kayip",
                                       "wilcoxon_p"]).sort_values("kosul_deger")
        wt.to_csv(hedef / f"kosul_{kosul}{ek}_wilcoxon_topluluk.csv", index=False)
        sekil_kosul(t, xe, hedef / f"sekil_kosul_{kosul}{ek}.png")
        tt = t.rename(columns=ETIKET_T).round(4)
        md += [f"## Koşul: {kosul}{ek} ({len(tam)} veri seti)", "",
               "Seçim kaybı (önce veri seti içinde, sonra veri setleri üzerinden ortalama):", "",
               tt.T.to_markdown(floatfmt=".4f"), "",
               "Topluluk seçicisi − sabit IForest (veri seti düzeyinde Wilcoxon):", "",
               tablo(wt), ""]

    (hedef / "OZET_TOPLULUK.md").write_text("\n".join(md), "utf8")
    print(durum)
    print(f"\n{len(d)} satır, {d.drop_duplicates(['veri','kosul','kosul_deger','tohum']).shape[0]} deney.")
    print(f"Yazıldı: {hedef}")


if __name__ == "__main__":
    main()
