"""Fixed runner speeds on lane lengths chosen for a common finish time."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
COLORS = ("#006d77", "#bc471c")


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 11, "pdf.fonttype": 42,
                         "text.color": "#172e48", "axes.labelcolor": "#172e48",
                         "axes.spines.top": False, "axes.spines.right": False})
    fig, (track, history) = plt.subplots(1, 2, figsize=(12, 5.8),
                                       gridspec_kw={"width_ratios": [1.05, 1]})
    common_time = 11.
    speeds = (10., 100/11)
    for name, lane, speed, color in zip("AB", (1, 0), speeds, COLORS):
        length = speed*common_time
        track.plot([0, length], [lane, lane], color=color, lw=10,
                   solid_capstyle="butt", alpha=.18)
        track.annotate("", xy=(length, lane), xytext=(0, lane),
                       arrowprops=dict(arrowstyle="->", color=color, lw=2.5))
        track.scatter([length], [lane], s=90, c=color, edgecolors="white", zorder=4)
        track.text(0, lane+.22, f"{name}   {speed:.3f} m/s", color=color,
                   fontsize=13, weight="bold")
        track.text(length/2, lane-.20, f"Lane length {length:g} m", color=color,
                   ha="center", va="top", fontsize=12)
        track.text(length, lane+.20, "Finish at 11 s", ha="right", color=color,
                   fontsize=11)
        t = np.linspace(0, common_time, 200)
        history.plot(speed*t, t, color=color, lw=2.8, label=f"Runner {name}")
        history.scatter([length], [common_time], s=90, c=color,
                        edgecolors="white", zorder=5)
    history.axhline(common_time, color="#172e48", ls="--", lw=1.3)
    history.text(3, 11.3, "Same clock time", fontsize=11, color="#172e48")
    track.set(title="Different physical lane lengths", xlabel="Physical distance (m)",
              xlim=(-3, 116), ylim=(-.6, 1.7), yticks=[], xticks=[0, 50, 100, 110])
    track.spines["left"].set_visible(False)
    history.set(title="Simultaneous finishes", xlabel="Physical distance (m)",
                ylabel="Ordinary clock time (s)", xlim=(0, 116), ylim=(0, 12.3),
                xticks=[0, 50, 100, 110], yticks=[0, 5, 10, 11])
    history.grid(color="#dfe7ec", lw=.7)
    history.set_axisbelow(True)
    history.legend(loc="lower right", frameon=False)
    fig.suptitle("Choose the lane lengths to synchronize the finishes",
                 fontsize=20, weight="bold", y=.97)
    fig.text(.5, .86, r"$L_i=v_iT_*,\qquad T_*=11\ \mathrm{s},\qquad L_A=110\ \mathrm{m},\quad L_B=100\ \mathrm{m}$",
             ha="center", fontsize=16)
    fig.text(.5, .10, r"$d\ell^2=a(u)^2dx^2+b^2du^2,\qquad a_A=1.1,\quad a_B=1$",
             ha="center", fontsize=14)
    fig.text(.5, .035, "Both finish at coordinate x = 100 m. A's lane measures 110 m physically. Speeds stay fixed.",
             ha="center", fontsize=11, color="#506078")
    fig.subplots_adjust(left=.065, right=.97, bottom=.25, top=.73, wspace=.27)
    fig.savefig(OUT/"synchronized-dash.png", dpi=180)
    fig.savefig(OUT/"synchronized-dash.pdf")
    # Chart-only version for the paper, whose text supplies the equations.
    for text in list(fig.texts):
        text.remove()
    fig.set_size_inches(12, 3.9)
    fig.subplots_adjust(left=.065, right=.97, bottom=.20, top=.86, wspace=.27)
    fig.savefig(OUT/"synchronized-dash-figure.pdf", bbox_inches="tight", pad_inches=.05)
