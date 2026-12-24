from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.special import ndtr

out = Path(__file__).parent
plt.rcParams.update({'font.family':'serif','font.size':9,'axes.labelcolor':'black','text.color':'black','axes.spines.top':False,'axes.spines.right':False})
x=np.linspace(.001,1,2500)
fig,axs=plt.subplots(1,3,figsize=(7,2.35),layout='constrained')
for sig,style in [(.35,'-'),(.70,'--')]:
    z=ndtr(np.log(4)/sig)
    dm=np.exp(-np.log(x/.25)**2/(2*sig**2))/(z*sig*np.sqrt(2*np.pi)*x)
    m=ndtr(np.log(x/.25)/sig)/z
    axs[0].plot(x,dm,style,color='black',label=rf'$\sigma={sig:.2f}$')
    axs[1].plot(x,m,style,color='black')
    assert abs(m[-1]-1)<1e-12
    assert abs(np.trapezoid(dm,x)-1)<1e-5
axs[0].set(xlabel=r'$r/M$',ylabel=r'$dm/dr$',title='Different shell profiles',xlim=(0,1))
axs[0].legend(frameon=False,fontsize=8)
axs[1].set(xlabel=r'$r/M$',ylabel=r'$m(r)/M$',title='Different enclosed masses',xlim=(0,1),ylim=(0,1.04))
y=np.linspace(2.001,8,400)
axs[2].plot(y,2/y**3,color='black')
axs[2].set(xlabel=r'$R/M$',ylabel=r'$M^2\mathcal{T}_R$',title='Identical exterior tides',xlim=(2,8))
axs[2].text(.47,.72,'Both profiles\n'+r'$\mathcal{T}_R=2M/R^3$',transform=axs[2].transAxes,fontsize=8)
for ax in axs:
    ax.grid(alpha=.16)
fig.savefig(out/'lognormal-interior-figure.pdf')
fig.savefig(out/'lognormal-interior-figure.png',dpi=220)
