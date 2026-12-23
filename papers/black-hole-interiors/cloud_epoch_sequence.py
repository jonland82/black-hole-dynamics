"""Illustrative piecewise-Kasner cloud, with prescribed timing and idealized bounces.

This is NOT a full solution of Einstein's equations across transitions.
Elapsed proper time tau=10-t; epoch boundaries t_n=10*2**(-n).
The frame is fixed and diagonal; axis roles change via the Kasner bounce map.
Requires numpy and matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

T0=10.0
U0=2.731984563901728
INITIAL_RADII=np.ones(3)

def initial_exponents(u):
    return np.array([-u,1+u,u*(1+u)])/(1+u+u*u)

def bounce(p):
    j=int(np.argmin(p))
    q=1+2*p[j]
    result=(p+2*p[j])/q
    result[j]=-p[j]/q
    return result

def make_states(count=9):
    p=initial_exponents(U0)
    radii=INITIAL_RADII.copy()
    states=[]
    for n in range(count):
        assert np.isclose(p.sum(),1,atol=1e-12)
        assert np.isclose(p@p,1,atol=1e-12)
        assert np.isclose(np.prod(radii),2.0**(-n),rtol=1e-12)
        states.append((T0*2.0**(-n),radii.copy(),p.copy()))
        # Integrate the current Kasner epoch until the chosen next boundary.
        radii=radii*2.0**(-p)
        new_p=bounce(p)
        # Check consistency of the bounce with the usual ordered BKL u-map.
        ordered=np.sort(p)
        u=ordered[2]/ordered[1]
        target=u-1 if u>=2 else 1/(u-1)
        new_ordered=np.sort(new_p)
        assert np.isclose(new_ordered[2]/new_ordered[1],target,rtol=1e-8)
        p=new_p
    return states

def radii_at(t,states):
    if not states[-1][0]<=t<=T0:
        raise ValueError('Time outside precomputed range')
    n=min(int(np.floor(np.log2(T0/t))),len(states)-1)
    start,radii,p=states[n]
    return radii*(t/start)**p

def plot_sequence(states,path):
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
    rng=np.random.default_rng(73)
    pts=rng.normal(size=(500,3))
    pts/=np.linalg.norm(pts,axis=1)[:,None]
    pts*=rng.random((len(pts),1))**(1/3)
    colors=plt.cm.coolwarm((pts[:,0]+1)/2)
    a,b=np.meshgrid(np.linspace(0,2*np.pi,28),np.linspace(0,np.pi,15))
    sphere=np.array([np.sin(b)*np.cos(a),np.sin(b)*np.sin(a),np.cos(b)])
    fig=plt.figure(figsize=(12,13),facecolor='white')
    fig.subplots_adjust(top=.88,bottom=.11,left=.02,right=.98,wspace=.02,hspace=.28)
    fig.suptitle('A cloud across successive idealized Kasner epochs',fontsize=20,y=.976)
    fig.text(.5,.936,'Illustrative completion: halve remaining time each epoch; update the directional exponents at each boundary.',ha='center',fontsize=11)
    fig.text(.5,.91,'Same particles, fixed camera, and identical spatial scale in every panel. No automatic enlargement.',ha='center',fontsize=10)
    labels=['X','Y','Z'];cols=['#c94343','#278855','#326bbb']
    for n,(t,radii,p) in enumerate(states):
        ax=fig.add_subplot(3,3,n+1,projection='3d')
        ax.set_proj_type('ortho')
        cloud=pts*radii
        ax.scatter(*cloud.T,c=colors,s=3,alpha=.6,depthshade=False)
        surface=sphere*radii[:,None,None]
        ax.plot_wireframe(*surface,color='#417d86',linewidth=.35,alpha=.4,rstride=2,cstride=2)
        # Reference sphere at the initial scale, as three faint great circles.
        theta=np.linspace(0,2*np.pi,100)
        for i in range(3):
            ring=np.zeros((3,len(theta)))
            ring[(i+1)%3]=np.cos(theta);ring[(i+2)%3]=np.sin(theta)
            ax.plot(*ring,color='#bbbbbb',lw=.5,ls=':')
            line=np.zeros((3,2));line[i]=[-radii[i],radii[i]]
            ax.plot(*line,color=cols[i],lw=2)
        ax.set(xlim=(-1.3,1.3),ylim=(-1.3,1.3),zlim=(-1.3,1.3))
        ax.set_box_aspect((1,1,1));ax.view_init(elev=22,azim=35)
        ax.set_axis_off()
        volume=100*np.prod(radii)
        ax.set_title(f'Step {n}   |   remaining t = {t:.4g} s\nVolume = {volume:.3g}% of initial',fontsize=11,pad=3)
        ax.text2D(.5,-.035,f'Next stretching direction: {labels[int(np.argmin(p))]}',transform=ax.transAxes,ha='center',fontsize=9)
    fig.text(.08,.07,'Red = X diameter; green = Y; blue = Z. Dotted sphere = initial size. Colors identify the same particles.',fontsize=10)
    fig.text(.08,.044,'Time is an illustrative 10-second analogy. Idealized instantaneous bounces; fixed diagonal frame; test particles.',fontsize=10)
    fig.text(.08,.023,'This construction is a prescribed kinematic model, not an exact black-hole interior or exact transition solution.',fontsize=10)
    fig.savefig(path,dpi=145,facecolor='white')
    plt.close(fig)

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    states=make_states()
    # Check the continuous volume law at interior times, not only boundaries.
    for t in np.geomspace(states[-1][0],T0,200):
        assert np.isclose(np.prod(radii_at(t,states)),t/T0,rtol=1e-12)
    plot_sequence(states,root/'cloud-epoch-shapes.png')
    print('Kasner constraints, BKL-map consistency, and volume law verified.')
    for n,(t,a,p) in enumerate(states):
        print(n,'remaining=',t,'radii=',a,'p=',p)
