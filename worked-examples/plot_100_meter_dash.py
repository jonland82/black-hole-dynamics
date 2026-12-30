"""A shared finish surface in a simple two-runner race.

Run with Python, NumPy and Matplotlib. Speeds are constant for illustration.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

OUT = Path(__file__).resolve().parent


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 11, "pdf.fonttype": 42, "text.color": "#172e48",
                         "axes.labelcolor": "#172e48"})
    fig = plt.figure(figsize=(10, 7.2), facecolor="white")
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    # The finish line extends through time to make a spacetime surface.
    lane, time = np.meshgrid(np.linspace(.5, 2.5, 2), np.linspace(0, 12, 2))
    ax.plot_surface(np.full_like(lane, 100), lane, time, color="#c6d1e0",
                    alpha=.42, shade=False, edgecolor="#8196b0", linewidth=.6,
                    zorder=1)
    colors = ("#006d77", "#bc471c")
    for name, y, finish, color in zip("AB", (1, 2), (10, 11), colors):
        t = np.linspace(0, finish, 200)
        x = 100*t/finish
        ax.plot(x, np.full_like(t, y), t, color=color, lw=3, zorder=5)
        ax.scatter([100], [y], [finish], color=color, edgecolor="white",
                   s=100, depthshade=False, linewidth=1.5, zorder=10)
        ax.plot([100,100], [y,y], [0,finish], color=color, lw=1.2,
                ls="--", zorder=3)
        ax.text(95, y-.12, finish+.65, f"{name}: {finish} s", color=color,
                fontsize=13, weight="bold", zorder=12)
    ax.set(xlabel="Distance x (meters)", ylabel="Lane y", zlabel="Time t (seconds)",
           xlim=(0,110), ylim=(.5,2.5), zlim=(0,12.3),
           xticks=[0,50,100], yticks=[1,2], yticklabels=["A", "B"],
           zticks=[0,5,10,11])
    ax.view_init(elev=23, azim=-62)
    ax.set_box_aspect((1.8,.8,1.2))
    ax.legend(handles=[Patch(facecolor="#c6d1e0", edgecolor="#8196b0",
                             alpha=.7, label=r"Finish surface: $x=100$ m"),
                       Line2D([0],[0],color=colors[0],lw=3,label="Runner A"),
                       Line2D([0],[0],color=colors[1],lw=3,label="Runner B")],
              loc="upper left", frameon=False, bbox_to_anchor=(-.03,.96))
    fig.suptitle("The 100 meter dash problem", fontsize=21, weight="bold", y=.97)
    fig.text(.5,.905,r"$x_A(t)=10t$     $x_B(t)=\frac{100}{11}t$     $\Sigma=\{(t,x,y):x=100\}$",
             ha="center",fontsize=14)
    fig.text(.5,.065,"Two different finish events belong to the same surface by definition.",
             ha="center", fontsize=12, weight="bold")
    fig.text(.5,.025,"Sharing that surface implies no synchronization, interaction, or common final event.",
             ha="center", fontsize=11, color="#506078")
    fig.subplots_adjust(left=.05,right=.91,bottom=.10,top=.86)
    fig.savefig(OUT/"100-meter-dash.png",dpi=180)
    fig.savefig(OUT/"100-meter-dash.pdf")
    # A chart-only version keeps labels readable when embedded in the paper.
    for text in list(fig.texts):
        text.remove()
    fig.set_size_inches(8, 5.1)
    ax.set_position([.025, .04, .92, .94])
    fig.savefig(OUT/"100-meter-dash-figure.pdf", bbox_inches="tight", pad_inches=.06)
