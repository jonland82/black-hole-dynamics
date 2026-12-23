from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
FIG=ROOT/'figures';FIG.mkdir(exist_ok=True)
sys.path.insert(0,str(ROOT))
from cloud_epoch_sequence import make_states

plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'text.color':'black','axes.labelcolor':'black'})
t=np.linspace(10,.1,800);r=t/10;tau=10-t
fig,axes=plt.subplots(1,2,figsize=(7,2.7),layout='constrained')
axes[0].plot(tau,r,color='black',lw=1.6)
axes[0].set(xlabel='Elapsed proper time (illustrative s)',ylabel=r'$V/V_0$',ylim=(0,1.05),xlim=(0,10),title='Predictable volume loss')
axes[1].plot(tau,r**(-1/3),label=r'$h_1/h_{1,0}$: stretching',color='#1a6575',lw=1.6)
axes[1].plot(tau,r**(2/3),label=r'$h_2/h_{2,0}=h_3/h_{3,0}$',color='#91552a',lw=1.6)
axes[1].set(xlabel='Elapsed proper time (illustrative s)',ylabel='Diameter / initial diameter',xlim=(0,10),title='Different directional behavior')
axes[1].legend(frameon=False,fontsize=7.5,loc='upper left')
for ax in axes:
 ax.grid(alpha=.15);ax.spines[['top','right']].set_visible(False)
fig.savefig(FIG/'volume-diameters.pdf');plt.close(fig)

u=2.731984563901728;s=[]
for n in range(1500):
 s.append(u/(1+u+u*u));u=u-1 if u>=2 else 1/(u-1)
fig,axes=plt.subplots(2,1,figsize=(7,4.8),layout='constrained')
for ax,N,color,title in [(axes[0],1500,'#176f77','1,500 successive epochs'),(axes[1],120,'#65418f','First 120 epochs, enlarged')]:
 ax.plot(np.arange(N),s[:N],color=color,lw=.65,marker='o' if N==120 else None,ms=2)
 ax.set(xlim=(0,N-1),ylim=(0,.35),ylabel=r'$S(u_n)$',xlabel=r'Epoch index $n$ (not proper time)',title=title)
 ax.set_yticks([0,.1,.2,1/3],['0','0.1','0.2','1/3'])
 ax.grid(axis='y',alpha=.2);ax.spines[['top','right']].set_visible(False)
fig.savefig(FIG/'bkl-sequence.pdf');plt.close(fig)

states=make_states();rng=np.random.default_rng(73)
pts=rng.normal(size=(450,3));pts/=np.linalg.norm(pts,axis=1)[:,None];pts*=rng.random((len(pts),1))**(1/3)
colors=plt.cm.coolwarm((pts[:,0]+1)/2)
a,b=np.meshgrid(np.linspace(0,2*np.pi,28),np.linspace(0,np.pi,15))
sphere=np.array([np.sin(b)*np.cos(a),np.sin(b)*np.sin(a),np.cos(b)])
fig=plt.figure(figsize=(7,7.4));fig.subplots_adjust(top=.98,bottom=.03,left=.01,right=.99,wspace=.02,hspace=.22)
for panel,n in enumerate([0,1,2,3,5,8]):
 t,radii,p=states[n]
 ax=fig.add_subplot(3,2,panel+1,projection='3d');ax.set_proj_type('ortho')
 cloud=pts*radii;ax.scatter(*cloud.T,c=colors,s=2,alpha=.65,depthshade=False)
 ax.plot_wireframe(*(sphere*radii[:,None,None]),color='#356b79',linewidth=.3,alpha=.45,rstride=2,cstride=2)
 theta=np.linspace(0,2*np.pi,80)
 for i,col in enumerate(['#b33939','#267340','#315e9e']):
  ring=np.zeros((3,len(theta)));ring[(i+1)%3]=np.cos(theta);ring[(i+2)%3]=np.sin(theta)
  ax.plot(*ring,color='#aaaaaa',lw=.35,ls=':')
  line=np.zeros((3,2));line[i]=[-radii[i],radii[i]];ax.plot(*line,color=col,lw=1.5)
 ax.set(xlim=(-1.25,1.25),ylim=(-1.25,1.25),zlim=(-1.25,1.25));ax.set_box_aspect((1,1,1))
 ax.view_init(elev=22,azim=35);ax.set_axis_off()
 ax.set_title(f'Step {n}: t = {t:.4g} s; V/V'+r'$_0$'+f' = {2.**(-n):.4g}',fontsize=9,pad=-1)
 ax.text2D(.5,-.01,'Next stretching axis: '+['X','Y','Z'][np.argmin(p)],transform=ax.transAxes,ha='center',fontsize=8)
fig.savefig(FIG/'cloud-sequence.pdf');plt.close(fig)
print('Created three publication figures.')
