"""Generate the two panels in Learning a Common Clock."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from bridge_score import scores

plt.rcParams.update({'font.size':9, 'pdf.fonttype':42, 'axes.spines.top':False,
                     'axes.spines.right':False, 'axes.edgecolor':'#8796a1'})
fig,(a,b) = plt.subplots(1,2,figsize=(6.45,2.35),layout='constrained')
navy, teal, rust = '#172e48','#007c79','#b24520'
for ax in (a,b):
    ax.grid(axis='y', color='#dee5ed')
    ax.set_axisbelow(True)
c = np.array([40,30,15,10,5])
for costs,color,label in [(c,navy,'Lane A'),(c[::-1],rust,'Lane B')]:
    a.plot(np.r_[0,costs.cumsum()],np.arange(6)*20,'o-',ms=3,color=color,label=label)
a.axvline(40,ls=':',color='gray')
a.set(xlabel='Resource used per traveler',ylabel='Distance covered (%)',xticks=range(0,101,20))
a.legend(frameon=False,loc='upper left',fontsize=8)
for y,color,mark,label in zip(np.array(scores).T,[navy,rust,teal],['x','s','o'],['Random','Fuel','Clock']):
    b.plot(range(1,13),y,mark,ms=4,color=color,label=label)
b.set(xlabel='Network',ylabel='Hits per 96 queries',xticks=[1,3,6,9,12],ylim=(-3,65))
b.legend(frameon=False,ncol=3,fontsize=8,columnspacing=.5,handletextpad=.2,loc='upper center')
fig.savefig(Path(__file__).resolve().parents[2]/'worked-examples'/'common-clock-figure.pdf')
