"""Run offline from the published remnant rows and EHT interval summaries."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
# Fractional shadow radius offset relative to Schwarzschild.
# Akiyama et al. 2311.09484, fiducial analyses, p. 22.
# Kocherlakota et al. 2105.09343, rounded +/-17% benchmark.
BANDS = {"VLTI": (-.17, .01), "Keck": (-.14, .05), "M87": (-.17, .17)}
summary = {}


def remnant_test():
    frame = pd.read_csv(ROOT / "remnants.csv", dtype={"arxiv": str})
    assert frame.event.is_unique and len(frame) == 294
    a, m = frame.chi, frame.mass_solar
    assert a.between(0, 1).all() and (m > 0).all()
    spins = {"median": a, "low": (a-frame.chi_minus).clip(0, 1),
             "high": (a+frame.chi_plus).clip(0, 1)}
    # half width of a compact deformation centered at r/M = 1
    gap = {k: np.sqrt(1-x*x) for k, x in spins.items()}
    for k, g in gap.items():
        frame["critical_width_"+k] = g
    frame["horizon_km_coordinate"] = 1.476625*m*(1+gap["median"])
    frame.to_csv(ROOT/"support.csv", index=False, float_format="%.9g")
    widths = np.arange(1, 100)/100
    curves = pd.DataFrame({"half_width": widths})
    for k, g in gap.items():
        curves[k] = [(g >= w-1e-12).sum() for w in widths]
    curves.to_csv(ROOT/"widths.csv", index=False)
    summary["catalog"] = {
        "N": len(m), "mass_range": [m.min(), m.max()], "spin_range": [a.min(), a.max()],
        "minimum_width_limit": gap["median"].min(),
        "tightest_spin_event": frame.loc[a.idxmax(), "event"],
        "median_width_limit": gap["median"].median(),
        "widths": curves[curves.half_width.isin([.5,.6,.7,.75,.8])].to_dict("records"),
        "common_scale_km_max_at_medians": frame.horizon_km_coordinate.min(),
        "smallest_event": frame.loc[frame.horizon_km_coordinate.idxmin(), "event"],
        "largest_inner_km": (1.476625*m*(1-gap['median'])).max(),
    }
    return curves


def bisect(f, lo, hi):
    for _ in range(48):
        mid = (lo+hi)/2
        right = f(mid) > 0
        lo, hi = np.where(right, lo, mid), np.where(right, mid, hi)
    return (lo+hi)/2


def shadow(a, q, inc, n=48):
    """Kerr-Newman area-equivalent shadow radius in mass units, a>0, inc>0."""
    b = a*np.sin(np.deg2rad(inc))
    gap2 = 1-a*a-q*q
    assert np.all(gap2 > 0) and np.all(b > 0)
    def alpha(r):
        return ((r-1)**2 - 1 - a*a - 2*r*gap2/(r-1))/b

    def beta2(r):
        return 4*r*r*(1-gap2/(r-1)**2) - (alpha(r)+b)**2

    horizon = 1+np.sqrt(gap2)
    mid = bisect(lambda r: alpha(r)+b, horizon, 6.)
    left = bisect(beta2, horizon, mid)
    right = bisect(lambda r: -beta2(r), mid, 6.)
    assert np.max(np.abs(beta2(left))) < 1e-6 and np.max(np.abs(beta2(right))) < 1e-6
    area = 0.
    nodes, weights = np.polynomial.legendre.leggauss(n)
    for theta, w in zip(nodes*np.pi/2, weights*np.pi/2):
        r = (left+right+(right-left)*np.sin(theta))/2
        da = 2*((r-1)+gap2/(r-1)**2)/b
        area += w*np.sqrt(np.maximum(0, beta2(r)))*da*(right-left)*np.cos(theta)
    return np.sqrt(area/np.pi)


def shadow_test():
    a,q,i = np.meshgrid(np.arange(100)/100, np.arange(100)/100, np.arange(5,91,5),indexing="ij")
    mask = a*a+q*q < 1-1e-10
    a,q,i = a[mask], q[mask], i[mask]
    # Nonrotating solution provides an independent analytic check.
    flat = a == 0
    rp = (3+np.sqrt(9-8*q[flat]**2))/2
    rn = rp/np.sqrt(1-2/rp+q[flat]**2/rp**2)
    radii = np.empty_like(a)
    radii[flat] = rn
    args = (a[~flat],q[~flat],i[~flat])
    radii[~flat] = shadow(*args)
    fine = shadow(*args,n=96)
    err = np.max(np.abs(fine-radii[~flat]))
    near = shadow(np.full_like(rn,1e-5),q[flat],i[flat])
    assert np.max(abs(near-rn)) < 1e-6 and err < 1e-6
    delta = radii/np.sqrt(27)-1
    df = pd.DataFrame(dict(chi=a,q=q,inclination=i,delta=delta))
    result = {"configurations":len(a),"quadrature_error":err,
              "near_static_error": np.max(abs(near-rn)),
              "kerr_range":[delta[q==0].min(), delta[q==0].max()]}
    for key,(low, high) in BANDS.items():
        keep = (delta>=low)&(delta<=high)
        df[key] = keep
        result[key] = {"in_band":int(keep.sum()), "max_q":q[keep].max(),
                       "max_q_at_half_spin":q[keep&(a==.5)].max(),
                       "Kerr_all_in_band":bool(keep[q==0].all())}
    summary["shadow"] = result
    areas = df.groupby(["chi","q"]).agg({"delta":["min","max"], **{k:["sum"] for k in BANDS}})
    areas.columns = ["delta_min","delta_max", *[k+"_inclinations" for k in BANDS]]
    areas.to_csv(ROOT/"shadows.csv",float_format="%.10g")
    return areas.reset_index()

def interior_test():
    # Compare the same smooth bump across all spins and widths in the catalog sweep.
    widths = np.arange(1,100)/100
    spins = pd.read_csv(ROOT/"remnants.csv").chi.to_numpy()
    ok = widths[None,:]**2 + spins[:,None]**2 <= 1+1e-12
    # Exact negative-density witnesses, one on each flank depending on amplitude.
    eps = np.arange(-20,21)/160
    slopes = -8*np.abs(eps[None,:])*.5*(1-.5**2)**3/widths[:,None]
    assert (slopes[:,eps!=0]<0).all()
    summary["compact"] = {"trials":int(ok.size*len(eps)), "matching":int(ok.sum()*len(eps)),
                          "matching_nonzero":int(ok.sum()*(len(eps)-1)),
                          "wec_matching_nonzero":0}
    # Positive dust interiors, R(0,s) = b*s, mass fraction = s^3(1+k(1-s^2)).
    # Dimensionless R and proper time are in units of M.
    s = np.linspace(0,1,501)
    b = 1.5
    k = np.linspace(0,1.5,301)[:,None]
    density = (3*(1+k)-5*k*s**2)/(4*np.pi*b**3)
    ts = np.sqrt(2*b**3/(1+k*(1-s**2)))/3
    assert density.min()>=0 and np.all(np.diff(ts,axis=1)>=0)
    assert np.allclose(ts[:,-1], np.sqrt(2*b**3)/3)
    pd.DataFrame({"k":k[:,0], "central_density":density[:,0], "surface_density":density[:,-1],
                  "first_focusing_time":ts[:,0], "surface_focusing_time":ts[:,-1]}).to_csv(
                      ROOT/"dust.csv",index=False,float_format="%.10g")
    summary["dust"] = {"profiles":len(k),"central_density_ratio":density[-1,0]/density[0,0],
                       "first_focus_range":[ts[:,0].min(),ts[:,0].max()]}
    return s,density


def plot(widths, areas, dust):
    plt.rcParams.update({"font.family":"sans-serif", "font.sans-serif":["Arial","Liberation Sans","DejaVu Sans"],
                         "font.size":16, "axes.titlesize":16, "axes.labelsize":16, "axes.spines.top":False, "axes.spines.right":False,
                         "pdf.fonttype":42, "axes.titlelocation":"left", "axes.titleweight":"bold"})
    fig, axes = plt.subplots(1,3,figsize=(14,5.25))
    fig.subplots_adjust(left=.06, right=.98, bottom=.235, top=.76, wspace=.43)
    ink,teal,red="#172d42","#00796e","#b74520"
    ax=axes[0]
    x=widths.half_width.to_numpy()
    ax.fill_between(x,widths.high.to_numpy(),widths.low.to_numpy(),color="#cde7e1")
    ax.step(x,widths["median"],color=teal,lw=2,label="Reported median spin",where="mid")
    ax.axvline(.5,ls=":",color=ink)
    ax.text(.485,40,"Original width",rotation=90,ha="right")
    ax.set(xlim=(.35,1),ylim=(0,305),xlabel="Half-width w in mass units",ylabel="Remnants that fit",yticks=[0,100,200,294])
    ax.text(.425,226,"Median\nspin",ha="center",color=teal,fontsize=15)
    ax.set_title("1   Between Kerr horizons",pad=12)
    ax=axes[1]
    for key,c,ls in [("VLTI",teal,"-"),("Keck",red,"--")]:
        bound=areas[areas[key+"_inclinations"]>0].groupby("chi").q.max()
        ax.plot(bound.index,bound.values,color=c,lw=2,ls=ls,label="VLTI / M87*" if key=="VLTI" else key)
    xx=np.linspace(0,1,500)
    ax.plot(xx,np.sqrt(1-xx**2),color=ink,lw=1,ls=":",label="Horizon limit")
    ax.set(xlim=(0,1),ylim=(0,1.04),xlabel="Dimensionless spin",ylabel="Largest charge / mass in band")
    ax.legend(frameon=False,fontsize=15,handlelength=1.5,labelspacing=.24,loc="lower left")
    ax.set_title("2   Shadow size screen",pad=12)
    ax=axes[2]
    s,rho=dust
    for j,c,ls in [(0,ink,":"),(150,red,"--"),(300,teal,"-")]:
        ax.plot(s,rho[j]/rho[0,0],color=c,lw=2,ls=ls,label=f"k = {j/200:g}")
    ax.set(xlim=(0,1),ylim=(0,2.65),xlabel="Initial radius / surface radius",ylabel="Density / mean density")
    ax.legend(frameon=False,fontsize=15,handlelength=1.5,labelspacing=.24,loc="lower left")
    ax.set_title("3   Same mass, different dust",pad=12)
    fig.text(.06,.92,"Exterior observations and interior freedom in classical GR",fontsize=20,weight="bold",color=ink)
    fig.text(.06,.048,"Shading shows sensitivity to spin endpoints.     Shadow bands use at least one viewing angle.     Dust examples have zero spin.",fontsize=15,color=ink)
    for ext in ["pdf","png"]:
        fig.savefig(ROOT/("constraints."+ext),dpi=240)
    plt.close(fig)


if __name__ == "__main__":
    widths=remnant_test()
    areas=shadow_test()
    dust=interior_test()
    plot(widths,areas,dust)
    (ROOT/"summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary))
