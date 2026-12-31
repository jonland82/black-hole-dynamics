"""Exact kinematic checks and scale drawing for Paper 19."""
from pathlib import Path
from math import sqrt, acos, degrees, isclose, hypot
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D, speed_a, speed_b = 100, 10, 100/11
side = sqrt(speed_a**2 - speed_b**2)
T = D/speed_b
Y = side*T
assert isclose(hypot(D,Y),110) and isclose(Y,10*sqrt(21))
assert isclose(speed_a**2-speed_b**2-side**2,0,abs_tol=1e-12)
print(f'T = {T:.3f} s, offset = {Y:.4f} m, angle = {degrees(acos(speed_b/speed_a)):.4f} degrees')

ink, blue, rust = '#172e48', '#1b5981', '#ac4824'
fig, ax = plt.subplots(figsize=(6.4,2.85))
fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(-14,132), ylim=(-10,55), aspect='equal')
ax.axis('off')
ax.axvspan(100,132,color='#eef3fb')
ax.axvline(100,color=ink,lw=1)
for t in (2.75,5.5,8.25):
    x = speed_b*t
    ax.plot([x,x],[0,side*t],ls=':',color='#8298aa')
    ax.text(x,-5,f'{x:.0f} m',ha='center',va='center',fontsize=9,color=ink)
for dy,color,label in [(side,rust,'A   110 m'),(0,blue,'B   100 m')]:
    ax.plot([0,D],[0,dy*T],color=color,lw=2)
    for t in (2.75,5.5,8.25,T):
        ax.plot(speed_b*t,dy*t,'o',ms=5,color=color)
    ax.text(D+3,dy*T,label,va='center',color=color,weight='bold')
ax.plot(0,0,'o',color=ink)
ax.text(0,-5,'Start',ha='center',va='center',color=ink)
ax.text(103,Y/2,'Finish plane\nx = 100 m',va='center',color=ink,fontsize=9)
ax.annotate('',xy=(94,Y),xytext=(94,0),arrowprops=dict(arrowstyle='<->',color=ink))
ax.text(91,Y/2,f'{Y:.2f} m',rotation=90,va='center',ha='right',fontsize=9,color=ink)
fig.savefig(Path(__file__).with_name('finish-plane-figure.pdf'))
