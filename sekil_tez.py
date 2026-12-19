"""Tezdeki şekilleri (Şekil 3.1 ve Şekil 4.1-4.5) sonuç dosyalarından üretir.
Çıktı: sonuclar/sekiller/. Topluluk değerleri sonuclar/analiz_topluluk/OZET_TOPLULUK.md içindendir."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import pandas as pd, numpy as np
from pathlib import Path
K = Path(__file__).resolve().parent
C = K / "sonuclar" / "sekiller"; C.mkdir(parents=True, exist_ok=True)
for w in ["Regular","Bold","Italic"]:
    try:
        fm.fontManager.addfont(f"/usr/share/fonts/truetype/liberation/LiberationSerif-{w}.ttf")
    except Exception:
        pass
plt.rcParams.update({"font.family":"serif","font.serif":["Liberation Serif","Times New Roman","DejaVu Serif"],"font.size":10,"axes.edgecolor":"#999999",
  "axes.labelcolor":"#191919","xtick.color":"#666666","ytick.color":"#666666","axes.spines.top":False,
  "axes.spines.right":False,"axes.linewidth":0.8,"savefig.dpi":300,"savefig.bbox":"tight"})
MAVI,TURUNCU,SU="#257de0","#f47230","#00b894"; GRI="#9a9a9a"; MET="#191919"; IK="#666666"; IZ="#e7e7e7"
tr=lambda v: f"{v:.2f}".replace(".",",").replace("-","−")
# ---------- Şekil 4.2 (seçicilerin sabit IForest'a göre farkı)
w=pd.read_csv(str(K / "sonuclar/analiz/wilcoxon_vs_iforest_dogrulama.csv"))
ad={"Rastgele":"Rastgele","Kararlılık (S)":"Kararlılık (S)","Perini vd. (2020)":"Perini kararlılığı (P)",
"Üst sıra uyumu (T)":"Üst sıra uyumu (T)","Gürültü dayanıklılığı (B)":"Gürültü dayanıklılığı (B)","Uzlaşma":"Uzlaşma (C)",
"ASOI":"ASOI","Risk duyarlı min(S,T,B)":"Risk duyarlı min(S, T, B)","Risk duyarlı min(S,T,B,ASOI)":"Risk duyarlı min(S, T, B, ASOI)"}
d=pd.DataFrame({"s":[ad[x] for x in w.secici],"m":w.ort_fark,"lo":w.ga95_alt,"hi":w.ga95_ust})
d=pd.concat([d,pd.DataFrame([{"s":"Topluluk seçicisi","m":0.0009,"lo":-0.0054,"hi":0.0069}])]).sort_values("m")
fig,ax=plt.subplots(figsize=(6.3,3.9))
y=np.arange(len(d))
ax.axvline(0,color=IK,lw=1,ls=(0,(4,3)),zorder=1)
ax.hlines(y,d.lo,d.hi,color=MAVI,lw=2,zorder=2)
ax.scatter(d.m,y,s=36,color=MAVI,edgecolor="white",linewidth=1.2,zorder=3)
ax.set_yticks(y); ax.set_yticklabels(d.s,color=MET)
ax.set_xlabel("Seçim kaybı farkı (seçici − sabit IForest)")
ax.grid(axis="x",color=IZ,lw=0.6); ax.set_axisbelow(True)
ax.tick_params(axis="y",length=0)
ax.text(0.003,len(d)-0.35,"sabit IForest",color=IK,fontsize=8.5,va="bottom")
ax.text(-0.06,-1.15,"← seçici daha iyi",color=IK,fontsize=8.5,ha="left")
ax.text(0.24,-1.15,"seçici daha kötü →",color=IK,fontsize=8.5,ha="right")
ax.set_xlim(-0.06,0.24); ax.set_ylim(-1.5,len(d)-0.3)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:tr(v)))
fig.savefig(C / "sekil_4_2.png"); plt.close(fig)
# ---------- Şekil 4.5 (kontaminasyon, iki panel)
a=pd.read_csv(str(K / "sonuclar/analiz/kosul_kontaminasyon_dengeli_aile_AP.csv"),index_col=0)
k=pd.read_csv(str(K / "sonuclar/analiz/kosul_kontaminasyon_dengeli_kayip.csv"),index_col=0)
k["topluluk"]=[0.1964,0.1232,0.1269,0.1368,0.1501]; k["tam"]=[0.1534,0.1563,0.1956,0.2169,0.2133]
x=np.array([0,1,3,5,10])
fig,(p1,p2)=plt.subplots(1,2,figsize=(6.5,3.3))
def ciz(ax,ser,stil,lab_y):
    for key,(lab,renk,lw,mk,ls) in stil.items():
        yv=ser[key].values
        ax.plot(x,yv,color=renk,lw=lw,marker=mk,ms=4.5 if mk else 0,ls=ls,markeredgecolor="white",markeredgewidth=0.8,zorder=3 if renk!=GRI else 2)
        ax.text(10.5,lab_y[key],lab,color=MET if renk!=GRI else IK,fontsize=8,va="center")
    ax.set_xticks(x); ax.set_xticklabels(["0","1","3","5","10"]); ax.set_xlim(-0.4,13.6)
    ax.set_xlabel("Eğitim verisindeki anomali oranı (%)"); ax.grid(axis="y",color=IZ,lw=0.6); ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,p:tr(v)))
    ax.tick_params(axis="x",length=3)
st1={"IForest":("IForest",MAVI,2,"o","-"),"LOF":("LOF",TURUNCU,2,"s","-"),"KNN":("KNN",SU,2,"^","-"),
     "OCSVM":("OCSVM",GRI,1,None,"-"),"PCA":("PCA",GRI,1,None,"-"),"HBOS":("HBOS",GRI,1,None,"-"),"ECOD":("ECOD",GRI,1,None,"-"),"COPOD":("COPOD",GRI,1,None,"-")}
ciz(p1,a,st1,{"IForest":0.402,"KNN":0.386,"ECOD":0.370,"HBOS":0.355,"COPOD":0.340,"OCSVM":0.324,"PCA":0.286,"LOF":0.253})
p1.set_ylabel("Ortalama AP"); p1.set_title("(a) Algoritma aileleri",fontsize=10,loc="left",color=MET)
st2={"sabit_iforest":("Sabit IForest",MAVI,2,"o","-"),"topluluk":("Topluluk",TURUNCU,2,"s","-"),"uzlasma":("Uzlaşma",SU,2,"^","-"),
     "kararlilik":("Kararlılık",GRI,1,None,"-"),"asoi":("ASOI",GRI,1,None,"-"),"tam":("Tam topluluk",GRI,1,None,(0,(3,2)))}
ciz(p2,k,st2,{"sabit_iforest":0.1455,"topluluk":0.1345,"uzlasma":0.158,"kararlilik":0.195,"asoi":0.224,"tam":0.2085})
p2.set_yticks([0.10,0.15,0.20,0.25]); p2.set_ylim(0.10,0.285)
p2.set_ylabel("Ortalama seçim kaybı"); p2.set_title("(b) Seçiciler",fontsize=10,loc="left",color=MET)
fig.tight_layout(w_pad=1.2); fig.savefig(C / "sekil_4_5.png"); plt.close(fig)

# ================================================================= ortak
GEL = ["annthyroid", "creditcard", "pendigits", "shuttle"]
DOG = ["breastw", "Cardiotocography", "Ionosphere", "letter", "musk", "optdigits", "PageBlocks",
       "satellite", "thyroid", "Waveform", "Wilt", "yeast"]
AD = {"creditcard": "Credit Card"}
AILE = ["IForest", "LOF", "KNN", "OCSVM", "PCA", "HBOS", "ECOD", "COPOD"]
ONEK = {"iforest": "IForest", "lof": "LOF", "knn": "KNN", "ocsvm": "OCSVM", "pca": "PCA",
        "hbos": "HBOS", "ecod": "ECOD", "copod": "COPOD"}
from matplotlib.patches import FancyBboxPatch

# ---------- Şekil 3.1 (bir deneyin işlem sırası)
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 46); ax.axis("off")
kutular = [  # (x, y, genişlik, başlık, alt metin)
    (1, 26, 29, "Veri seti", "Gruplu bölünme:\neğitim %80, kalibrasyon %10,\ntest %10"),
    (35.5, 26, 29, "Aday modeller", "8 aileden 19 aday\neğitim bölümünde eğitilir"),
    (70, 26, 29, "Güvenilirlik göstergeleri", "S, P, T, B, C ve ASOI;\netiketsiz kalibrasyon\nkümesinde hesaplanır"),
    (70, 2, 29, "Seçiciler", "Her seçici bir aday\n(ya da üçlü topluluk) belirler"),
    (35.5, 2, 29, "Test değerlendirmesi", "Seçilen modelin test AP\ndeğeri ve seçim kaybı"),
    (1, 2, 29, "Karşılaştırma", "Veri seti düzeyinde Wilcoxon\nve Holm düzeltmesi"),
]
for i, (x, y, w_, bas, alt) in enumerate(kutular):
    etiketli = i in (4, 5)
    ax.add_patch(FancyBboxPatch((x, y), w_, 17, boxstyle="round,pad=0.3,rounding_size=1.2",
                                fc="#eef4fc" if not etiketli else "#fdf0e8",
                                ec=MAVI if not etiketli else TURUNCU, lw=1))
    ax.text(x + w_ / 2, y + 12.6, bas, ha="center", va="center", fontsize=9, fontweight="bold", color=MET)
    ax.text(x + w_ / 2, y + 5.4, alt, ha="center", va="center", fontsize=7.3, color="#333333", linespacing=1.25)
ok = dict(arrowstyle="-|>", color=IK, lw=1, mutation_scale=9)
for a_, b_ in [((30.6, 34.5), (35.0, 34.5)), ((65.1, 34.5), (69.5, 34.5)), ((84.5, 25.6), (84.5, 19.6)),
               ((69.5, 10.5), (65.1, 10.5)), ((35.0, 10.5), (30.6, 10.5))]:
    ax.annotate("", xy=b_, xytext=a_, arrowprops=ok)
ax.text(33, 21.5, "test etiketleri yalnızca turuncu çerçeveli adımlarda kullanılır", ha="center", va="center",
        fontsize=7.6, color=TURUNCU, style="italic")
fig.savefig(C / "sekil_3_1.png"); plt.close(fig)

# ---------- Şekil 4.1 (19 adayın veri seti bazında AP değerleri)
ap = pd.read_csv(str(K / "sonuclar/analiz/aday_AP_ortalama.csv"), index_col=0)
sira = GEL + DOG
fig, ax = plt.subplots(figsize=(6.3, 4.9))
for j, v in enumerate(sira):
    y = len(sira) - 1 - j - (0.6 if j >= len(GEL) else 0)
    deg = ap.loc[v]
    diger = deg.drop("iforest_n100")
    ax.scatter(diger.values, np.full(len(diger), y), s=16, color=GRI, alpha=0.75, edgecolor="none", zorder=2)
    ax.scatter([deg.max()], [y], s=22, facecolor="none", edgecolor=MET, lw=0.9, zorder=3)
    ax.scatter([deg["iforest_n100"]], [y], s=30, color=MAVI, edgecolor="white", lw=0.8, zorder=4)
    ax.hlines(y, deg.min(), deg.max(), color=IZ, lw=1, zorder=1)
ys = [len(sira) - 1 - j - (0.6 if j >= len(GEL) else 0) for j in range(len(sira))]
ax.set_yticks(ys); ax.set_yticklabels([AD.get(v, v) for v in sira], color=MET)
ax.axhline(ys[len(GEL) - 1] - 0.8, color="#cccccc", lw=0.6)
ax.text(1.0, ys[0] + 0.55, "geliştirme", ha="right", fontsize=8, color=IK, style="italic")
ax.text(1.0, ys[len(GEL)] + 0.55, "doğrulama", ha="right", fontsize=8, color=IK, style="italic")
ax.set_xlim(-0.02, 1.02); ax.set_ylim(-0.8, len(sira) - 0.2)
ax.set_xlabel("Ortalama test AP değeri (20 tohum)")
ax.grid(axis="x", color=IZ, lw=0.6); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"{v:.1f}".replace(".", ",")))
from matplotlib.lines import Line2D
el_ = [Line2D([], [], marker="o", ls="", color=GRI, ms=4.5, label="Diğer adaylar"),
       Line2D([], [], marker="o", ls="", color=MAVI, ms=6, label="Varsayılan IForest"),
       Line2D([], [], marker="o", ls="", mfc="none", mec=MET, ms=5, label="En iyi aday")]
ax.legend(handles=el_, loc="upper center", bbox_to_anchor=(0.5, -0.11), ncol=3, frameon=False, fontsize=8.5,
          handletextpad=0.3, columnspacing=1.6)
fig.savefig(C / "sekil_4_1.png"); plt.close(fig)

# ---------- Şekil 4.3 (seçilen modellerin aile dağılımı ve en iyi adayın ailesi)
sk = pd.read_csv(str(K / "sonuclar/analiz/secim_kararlari_dogal.csv"))
sk["aile"] = sk.secilen.str.split("_").str[0].map(ONEK)
sk["oaile"] = sk.oracle_aday.str.split("_").str[0].map(ONEK)
SEC = [("kararlilik", "Kararlılık (S)"), ("perini", "Perini kararlılığı (P)"), ("ust_uyum", "Üst sıra uyumu (T)"),
       ("dayaniklilik", "Gürültü dayanıklılığı (B)"), ("uzlasma", "Uzlaşma (C)"), ("asoi", "ASOI"),
       ("risk_min", "Risk duyarlı min(S, T, B)"), ("risk_min_asoi", "Risk duyarlı min(S, T, B, ASOI)")]
pay = pd.crosstab(sk.secici, sk.aile, normalize="index").reindex(columns=AILE, fill_value=0) * 100
kah = sk[sk.secici == "sabit_iforest"].oaile.value_counts(normalize=True).reindex(AILE, fill_value=0) * 100
RENK = {"IForest": "#b8521e", "LOF": "#2a5caa", "KNN": "#7a9fd6", "OCSVM": "#6d6a63", "PCA": "#c8c1b2",
        "HBOS": "#e9a878", "ECOD": "#7a5a9a", "COPOD": "#bba7d3"}
ACIK = {"KNN", "PCA", "HBOS", "COPOD"}
satir = [(ad_, pay.loc[k_]) for k_, ad_ in SEC] + [("En iyi aday (kâhin)", kah)]
fig, ax = plt.subplots(figsize=(6.3, 3.9))
for i, (ad_, s_) in enumerate(satir):
    y = len(satir) - 1 - i + (0 if i < len(SEC) else -0.4)
    sol = 0
    for a_ in AILE:
        v = s_[a_]
        if v > 0:
            ax.barh(y, v, left=sol, height=0.68, color=RENK[a_], edgecolor="white", lw=0.8)
            if v >= 10:
                ax.text(sol + v / 2, y, f"%{v:.0f}", ha="center", va="center", fontsize=7.5,
                        color=MET if a_ in ACIK else "white")
        sol += v
ys = [len(satir) - 1 - i + (0 if i < len(SEC) else -0.4) for i in range(len(satir))]
ax.set_yticks(ys); ax.set_yticklabels([a for a, _ in satir], color=MET)
ax.set_xlim(0, 100); ax.set_xlabel("Doğal koşuldaki 320 deneyin yüzdesi")
ax.tick_params(axis="y", length=0); ax.spines["left"].set_visible(False)
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"%{v:.0f}"))
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=RENK[a], label=a) for a in AILE], loc="lower center", bbox_to_anchor=(0.42, 1.0),
          ncol=8, frameon=False, fontsize=8, handlelength=1, handletextpad=0.35, columnspacing=0.9)
fig.savefig(C / "sekil_4_3.png"); plt.close(fig)

# ---------- Şekil 4.4 (gösterge-başarı korelasyonlarının dağılımı)
g = pd.read_csv(str(K / "sonuclar/analiz/gosterge_AP_iliskisi.csv"), index_col=0)
GOS = [("Kararlılık S", "S"), ("Perini", "P"), ("Üst uyum T", "T"), ("Dayanıklılık B", "B"), ("Uzlaşma", "C"), ("ASOI", "ASOI")]
fig, ax = plt.subplots(figsize=(6.3, 3.4))
rng = np.random.default_rng(3)
ax.axhline(0, color=IK, lw=0.9, ls=(0, (4, 3)), zorder=1)
for i, (k_, lab) in enumerate(GOS):
    for grup, renk, mk in [(GEL, TURUNCU, "s"), (DOG, MAVI, "o")]:
        v = g.loc[grup, k_].values
        ax.scatter(i + rng.uniform(-0.17, 0.17, len(v)), v, s=20, color=renk, marker=mk, alpha=0.85,
                   edgecolor="white", lw=0.5, zorder=3)
    med = g[k_].median()
    ax.hlines(med, i - 0.3, i + 0.3, color=MET, lw=1.8, zorder=4)
ax.set_xticks(range(len(GOS))); ax.set_xticklabels([l for _, l in GOS], color=MET)
ax.set_ylabel("Spearman ρ (gösterge ile test AP)"); ax.set_ylim(-0.8, 0.9)
ax.grid(axis="y", color=IZ, lw=0.6); ax.set_axisbelow(True); ax.tick_params(axis="x", length=0)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"{v:.1f}".replace(".", ",").replace("-", "−")))
el_ = [Line2D([], [], marker="s", ls="", color=TURUNCU, ms=5, label="Geliştirme veri setleri (4)"),
       Line2D([], [], marker="o", ls="", color=MAVI, ms=5, label="Doğrulama veri setleri (12)"),
       Line2D([], [], color=MET, lw=1.8, label="Medyan (16 veri seti)")]
ax.legend(handles=el_, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False, fontsize=8.5)
fig.savefig(C / "sekil_4_4.png"); plt.close(fig)
