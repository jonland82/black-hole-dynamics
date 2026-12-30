"""Compare the race in original and lane-dependent time coordinates."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
COLORS = ("#006d77", "#bc471c")


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 11, "pdf.fonttype": 42,
                         "text.color": "#172e48", "axes.labelcolor": "#172e48"})
    fig = plt.figure(figsize=(13, 6.5), facecolor="white")
    for panel, warped in enumerate((False, True), 1):
        ax = fig.add_subplot(1, 2, panel, projection="3d", computed_zorder=False)
        lane, time = np.meshgrid(np.linspace(.75, 2.25, 2), np.linspace(0, 12, 2))
        ax.plot_surface(np.full_like(lane, 100), lane, time, color="#c6d1e0",
                        alpha=.27, shade=False, edgecolor="#a3b2c5", zorder=1)
        for name, y, finish, color in zip("AB", (1, 2), (10, 11), COLORS):
            s = np.linspace(0, 1, 200)
            z = 10*s if warped else finish*s
            ax.plot(100*s, np.full_like(s, y), z, color=color, lw=3, zorder=5)
            end = 10 if warped else finish
            ax.scatter([100], [y], [end], s=80, color=color, edgecolor="white",
                       depthshade=False, linewidth=1.4, zorder=10)
            ax.text(94, y-.08, end+.6, f"{name}: {end:g} s", color=color,
                    weight="bold", fontsize=12, zorder=12)
        if warped:
            ax.plot([100, 100], [1, 2], [10, 10], color="#172e48", lw=2,
                    ls="--", zorder=7)
        ax.set(xlabel="Distance x (m)", ylabel="Lane", zlabel="Warped time τ (s)" if warped else "Original time t (s)",
               xlim=(0, 110), ylim=(.75, 2.25), zlim=(0, 12.4),
               xticks=[0, 50, 100], yticks=[1, 2], yticklabels=["A", "B"],
               zticks=[0, 5, 10])
        ax.view_init(elev=23, azim=-62)
        ax.set_box_aspect((1.6, .75, 1.2))
        ax.set_title("Warped coordinates" if warped else "Original coordinates",
                     fontsize=16, weight="bold", pad=17)
    fig.suptitle("Aligning the finish times by changing the time coordinate",
                 fontsize=20, weight="bold", y=.98)
    fig.text(.5, .90, r"$\tau_A=t,\qquad\tau_B=\frac{10}{11}t$",
             ha="center", fontsize=17)
    fig.text(.27, .12, r"$T_A=10\ \mathrm{s},\quad T_B=11\ \mathrm{s}$",
             ha="center", fontsize=14)
    fig.text(.75, .12, r"$\tau_A^{\rm finish}=\tau_B^{\rm finish}=10\ \mathrm{s}$",
             ha="center", fontsize=14)
    fig.text(.5, .045, "The same two races, drawn with different time coordinates. Stopwatch durations remain 10 s and 11 s.",
             ha="center", fontsize=12, color="#506078")
    fig.subplots_adjust(left=.015, right=.94, bottom=.18, top=.81, wspace=.12)
    fig.savefig(OUT/"warped-dash.png", dpi=170)
    fig.savefig(OUT/"warped-dash.pdf")
