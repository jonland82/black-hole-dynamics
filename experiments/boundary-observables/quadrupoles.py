"""Reproduce GW241011 diagnostics from the LVK Fig. 9 joint posterior."""
from pathlib import Path
import argparse
import csv
import hashlib
import json

import numpy as np
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FILE = HERE/"gw241011.csv"
GROUP = "1754036934_siqm_analysis_data0_1412725132-9554443_analysis_H1V1_merge_result:Resampled"
DIGEST = "4840770efe4f549287db47a322e56382e034ca6dc1dbf14b0c07e7454a226e2a"


def extract(path):
    import h5py
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the GW241011 two-parameter file from Zenodo 17343574")
    with h5py.File(path, "r") as f:
        d = f[GROUP]["posterior_samples"][()]
    q = d["mass_ratio"]
    assert np.allclose(q,d["mass_2_source"]/d["mass_1_source"])
    np.savetxt(FILE,np.c_[q,d["dQuadMon1"],d["dQuadMon2"]],delimiter=",",
               header="q,delta_kappa_1,delta_kappa_2",comments="",fmt="%.17g")


def quantify(q, x, y):
    assert len(x)==4116 and np.all((.1<=q)&(q<=1))
    # No independence assumed between the two shifts and the mass ratio.
    values={"mass ratio":q, "primary":x, "secondary":y, "multiplier":1/q**2,
            "area contrast":x-q*q*y, "equal shift contrast":x-y}
    quant={k:np.quantile(v,[.05,.5,.95]).tolist() for k,v in values.items()}
    with (HERE/"quadrupoles.json").open("w") as file:
        json.dump({"rows":len(x),"quantiles":[.05,.5,.95],"values":quant},file,indent=2)
    print(quant)
    with (HERE/"overlap.csv").open("w",newline="") as fp:
        writer=csv.writer(fp,lineterminator="\n")
        writer.writerow(["primary_cut","half_tolerance","area","equal","both","area_only","equal_only"])
        for cut in [.5,1,2]:
            for h in [.25,.5,1,2,5,10,20,40,80]:
                area=(abs(y-x/q**2)<=h)&(abs(x)<=cut)
                equal=(abs(y-x)<=h)&(abs(x)<=cut)
                writer.writerow([cut,h,area.sum(),equal.sum(),(area&equal).sum(),
                                 (area&~equal).sum(),(equal&~area).sum()])


def plot(q,x,y):
    plt.rcParams.update({"pdf.fonttype":42,"font.size":10,"axes.spines.top":False,
                         "axes.spines.right":False})
    fig,axes=plt.subplots(1,2,figsize=(9.6,4.3),layout="constrained")
    xx=np.linspace(-2,2,200)
    mult=np.quantile(q**-2,[.05,.5,.95])
    for j,ax in enumerate(axes):
        ax.scatter(x,y,s=5 if not j else 12,color="#1e3652",alpha=.16 if not j else .55,
                   edgecolors="none",rasterized=True)
        ax.fill_between(xx,mult[0]*xx,mult[2]*xx,color="#00766c",alpha=.18)
        ax.plot(xx,mult[1]*xx,c="#00766c",lw=2,label="Shared area")
        ax.plot(xx,xx,c="#b14118",lw=2,ls="--",label="Equal shifts")
        ax.plot(0,0,marker="*",color="black",ms=10,label="Kerr")
        ax.set(xlim=(-2.7,2.7) if not j else (-2,2),ylim=(-500,500) if not j else (-30,30),
               xlabel=r"Primary shift $\delta\kappa_1$",ylabel=r"Secondary shift $\delta\kappa_2$")
        ax.set_title(["GW241011   /   Joint posterior","Same samples   /   Center enlarged"][j],
                     loc="left",weight="bold",fontsize=12,pad=10)
    axes[1].legend(frameon=False,loc="upper left",fontsize=9)
    fig.supxlabel("Data from LIGO, Virgo and KAGRA  •  doi.org/10.5281/zenodo.17343574  •  CC BY 4.0  •  Replotted with model predictions",
                  fontsize=8,color="#37495d")
    fig.savefig(HERE/"quadrupoles.pdf",dpi=200)
    fig.savefig(HERE/"quadrupoles.png",dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract",type=Path,help="LVK GW241011_2params_posterior_samples.h5")
    args=parser.parse_args()
    if args.extract:
        extract(args.extract)
    q,x,y=np.loadtxt(FILE,delimiter=",",skiprows=1,unpack=True)
    quantify(q,x,y)
    plot(q,x,y)
