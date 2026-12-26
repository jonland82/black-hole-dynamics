"""Rebuild both figures with Python 3, NumPy and Matplotlib. No input files."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from matplotlib.patches import Circle
out = Path(__file__).resolve().parent
pi=np.pi
def sphere():
    fig,ax=plt.subplots(figsize=(6,4.4),facecolor="#071629")
    fig.subplots_adjust(0,0,1,1)
    ax.set(xlim=(-1.43,1.43),ylim=(-1.05,1.05),aspect="equal")
    ax.axis("off")
    def line(x,y,a=.6,w=.45,col="#85dfff",**kw):
        ax.plot(x,y,lw=w,color=col,alpha=a,**kw)
    def glow(x,y,r):
        for t in np.linspace(1,.06,50):
            ax.add_patch(Circle((x,y),r*t,color="#ffbd55",alpha=.012,ec="none",zorder=4))
        ax.add_patch(Circle((x,y),r*.1,color="#fff4bb",zorder=5))
    # Orthographic grid on a tilted unit sphere, with three open caps.
    v=np.linspace(0,2*pi,1100)
    angles=np.deg2rad([88,208,332])
    axes=np.array([[.96*np.cos(a),.96*np.sin(a),.28] for a in angles])
    def grid(x,y,z):
        p=np.stack([x,.94*y-.341174*z,.341174*y+.94*z])
        mask=np.max(axes@p,axis=0)>np.cos(.39)
        for front in [True,False]:
            line(np.where(mask|((p[2]>0)!=front),np.nan,p[0]),p[1],.28 if front else .12,.36)
    for a in np.linspace(0,pi,22,endpoint=False):
        grid(np.cos(a)*np.cos(v),np.sin(v),np.sin(a)*np.cos(v))
    for a in np.linspace(-1.46,1.46,24):
        grid(np.cos(a)*np.cos(v),np.full_like(v,np.sin(a)),np.cos(a)*np.sin(v))
    line(np.cos(v),np.sin(v),.72,.72)
    for a,n in zip(angles,axes):
        e=np.array([-np.sin(a),np.cos(a),0])
        f=np.cross(n,e)
        def project(t,h):
            r=np.sin(.39)*(.17*t+.83*t**4)
            d=np.cos(.39)*(1-(1-t)**1.55)
            return np.outer(n[:2],d)+np.outer(e[:2],r*np.cos(h))+np.outer(f[:2],r*np.sin(h))
        h=np.linspace(0,2*pi,201)
        t=np.linspace(0,1,240)
        for u in np.linspace(.1,1,22):
            line(*project(u,h),.58 if u<1 else 1,.42 if u<1 else .95)
        for u in np.linspace(0,2*pi,26,endpoint=False):
            line(*project(t,u),.7,.43)
    line([0,-.8],[0,.6],.9,.8,"#ffc86d",ls=(0,(4,4)))
    for a in [.68,-1.32]:
        x,y=.9*np.cos(a),.9*np.sin(a)
        for r in [.06,.1,.14,.18]:
            line(x+r*np.sin(v)*np.sin(a)+.35*r*np.cos(v)*np.cos(a),
                 y-r*np.sin(v)*np.cos(a)+.35*r*np.cos(v)*np.sin(a),.55,.48)
        glow(x,y,.11)
        ax.add_patch(Circle((x,y),.031,color="#efb14e"))
    glow(0,0,.13)
    for title,pt,dest in [('Shared label',(0,0),(1.32,.09)),('Local collapse',(-.16,.82),(-1.35,.91)),
                          ('Radial scale',(-.56,.42),(-1.36,.58))]:
        ax.annotate(title,pt,dest,color='white',fontsize=8,ha='left' if dest[0]<0 else 'right',
            arrowprops=dict(arrowstyle='-',lw=.65,color='#e0ebf6',connectionstyle='angle,angleA=0,angleB=65'))
    fig.savefig(out/'funnels.png',dpi=360)
    plt.close(fig)
def bounds():
    # Sample the positive part of H only before the marginal surface.
    x=np.linspace(.15,0.85,401)
    def ceiling(n):
        h=(2*pi-2*x[:,None])*np.linspace(.0001,1,n)
        q=(h-np.sin(h))/(1-np.cos(h))
        H=q-np.tan(x[:,None])*(1-q/np.tan(h/2))
        return 1/H.max(axis=1)
    lim=ceiling(4001)
    assert np.max(abs(lim/ceiling(2001)-1))<1e-4
    safe=np.sin(x)**2/pi
    assert np.all(lim>safe)
    fig,ax=plt.subplots(figsize=(6.3,2.65))
    ax.fill_between(x,.003, safe,color='#e1eff1')
    ax.plot(x,lim,color='#0c4855',label='Numerical limiting slope')
    ax.plot(x,safe,'--',color='#ae521f',label='Sufficient bound')
    ax.scatter([.4,.4],[.04,1],s=23,c=['#146e73','#982c22'],zorder=4)
    ax.set(yscale='log',xlabel=r'Shell coordinate $\chi$ (radians)',ylabel=r'Logarithmic slope $A^\prime/A$',xlim=(.15,0.85),ylim=(.004,12))
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.24)
    ax.legend(loc='lower right',fontsize=8,frameon=False)
    fig.tight_layout()
    fig.savefig(out/'slopes.pdf',metadata={'CreationDate':None})
    plt.close(fig)
if __name__=='__main__':
    sphere()
    bounds()
