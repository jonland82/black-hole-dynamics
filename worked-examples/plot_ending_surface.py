"""Plot an angular slice of the two-core dust ending surface t=T(z).

Run from the repository root with Python, NumPy, SciPy and Matplotlib.
The two plotted angular coordinates parameterize a unit S2 slice in S3.
They are coordinate labels, not Euclidean distances in physical space.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import cumulative_trapezoid

from plot_two_collapses import C, TIMES, T0, weight

OUT = Path(__file__).resolve().parent


def surface(longitude, latitude):
    chi_a = np.arccos(np.clip(np.cos(latitude)*np.cos(longitude), -1, 1))
    chi_b = np.pi-chi_a
    grid = np.linspace(0, np.pi/2, 20001)
    integrals = cumulative_trapezoid([weight(x) for x in grid], grid, initial=0)
    ending = np.full_like(chi_a, T0)
    for chi, lifetime, coefficient in zip((chi_a, chi_b), TIMES, C):
        inside = chi < 1.50
        ending[inside] = lifetime*np.exp(coefficient*np.interp(chi[inside], grid, integrals))
    return ending


if __name__ == "__main__":
    lon = np.linspace(-.55, np.pi+.55, 241)
    lat = np.linspace(-1.10, 1.10, 161)
    x, y = np.meshgrid(lon, lat)
    t = surface(x, y)
    points = [(0.20, 0., 10., "A", "#006d77"),
              (np.pi-.20, 0., 11., "B", "#bc471c")]
    assert np.allclose(surface(np.array([p[0] for p in points]),
                               np.array([p[1] for p in points])), [10, 11])
    plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans",
                         "text.color": "#172e48", "axes.labelcolor": "#172e48"})
    fig = plt.figure(figsize=(11, 7.5), facecolor="white")
    ax = fig.add_subplot(projection="3d", computed_zorder=False)
    ax.plot_surface(x, y, t, cmap="cividis", rcount=120, ccount=160,
                    linewidth=0, antialiased=True, alpha=.90, vmin=10, vmax=11.5,
                    zorder=1)
    # A meridian joins the two marked endpoints on the same surface.
    line_x = np.linspace(.20, np.pi-.20, 400)
    line_t = surface(line_x, np.zeros_like(line_x))
    ax.plot(line_x, np.zeros_like(line_x), line_t+.007, color="#172e48", lw=2.2,
            zorder=5)
    for px, py, pt, name, color in points:
        ax.scatter([px], [py], [pt+.018], s=95, c=color, edgecolors="white",
                   linewidths=1.5, depthshade=False, zorder=20)
        ax.plot([px, px], [py, py], [9.75, pt], color=color, lw=1.5, ls="--")
        ax.text(px, py-.26, pt+.08, f"{name}   {pt:g} Gyr", color=color,
                fontsize=13, weight="bold", zorder=25)
    ax.set(xlabel="Longitude (radians)", ylabel="Latitude (radians)",
           zlabel="Singular ending age T (Gyr)", zlim=(9.75, 11.65),
           xticks=[0, np.pi/2, np.pi], xticklabels=["0", "π/2", "π"],
           yticks=[-1, 0, 1], zticks=[10, 10.5, 11, 11.5])
    ax.view_init(elev=30, azim=-62)
    ax.set_box_aspect((2.0, 1.15, .90))
    fig.suptitle("Two ending ages on one connected surface", x=.5, y=.96,
                 fontsize=19, weight="bold")
    fig.text(.5, .90, r"$t=T(z)=2\pi A(z)$" +
             "   •   angular slice of the paper's closed dust model", ha="center", fontsize=12)
    fig.text(.5, .055, "The dark curve follows neighboring endings. Each point belongs to a different dust history.",
             ha="center", fontsize=11)
    fig.text(.5, .025, "Height shows ending age. The two horizontal axes label position on a spherical spatial slice.",
             ha="center", fontsize=10, color="#506078")
    fig.subplots_adjust(left=.02, right=.94, bottom=.09, top=.87)
    fig.savefig(OUT/"ending-surface.png", dpi=180)
    fig.savefig(OUT/"ending-surface.pdf")

    try:
        import plotly.graph_objects as go
    except ImportError:
        pass
    else:
        interactive = go.Figure(go.Surface(x=x, y=y, z=t, colorscale="Cividis",
                                colorbar=dict(title="Ending age (Gyr)"), opacity=.94))
        interactive.add_trace(go.Scatter3d(x=line_x, y=np.zeros_like(line_x), z=line_t+.007,
                              mode="lines", line=dict(color="#172e48", width=6),
                              name="Neighboring endings"))
        for px, py, pt, name, color in points:
            interactive.add_trace(go.Scatter3d(x=[px], y=[py], z=[pt+.018],
                                  mode="markers+text", text=[f"{name}: {pt:g} Gyr"],
                                  textposition="top center", name=name,
                                  marker=dict(size=7, color=color)))
        interactive.update_layout(title="Two ending ages on one connected surface",
                      scene=dict(xaxis_title="Longitude (radians)",
                                 yaxis_title="Latitude (radians)",
                                 zaxis_title="Singular ending age (Gyr)",
                                 aspectratio=dict(x=2, y=1.15, z=.9)),
                      margin=dict(l=0, r=0, b=0, t=60))
        interactive.write_html(OUT/"ending-surface.html", include_plotlyjs=True)
