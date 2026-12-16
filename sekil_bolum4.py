"""Tezdeki Şekil 4.1 ve Şekil 4.2'yi sonuç dosyalarından üretir.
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
# ---------- Şekil 4.1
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
fig.savefig(C / "sekil_4_1.png"); plt.close(fig)
# ---------- Şekil 4.2 (kontaminasyon, iki panel)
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
fig.tight_layout(w_pad=1.2); fig.savefig(C / "sekil_4_2.png"); plt.close(fig)
