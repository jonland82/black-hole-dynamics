# Black Hole Dynamics

Research manuscripts, supporting figures, and notes on black hole interiors,
collapse, cosmology, and dynamical systems.

## Layout

- `papers/`: one directory per paper, containing its LaTeX source and supplied
  compiled PDF. Supporting scripts and figures stay with the paper that uses them.
  - `bkl-collapse/`: *Order and Chaos in Free Fall Inside a Black Hole*.
  - `black-hole-interiors/`: black hole interiors manuscript, Python figure
    generators, and `figures/`; see its `README.txt` for build details.
  - [boundary-multipoles](papers/boundary-multipoles/boundary-multipoles.pdf):
    *Global Boundary Constraints on Interior Deformation and Exterior Black
    Hole Multipoles*. Kerr reconstruction and a conditional inspiral test.
    See the [build notes](papers/boundary-multipoles/README.md).
  - `collapse-phase/`: *A Common Temporal Phase for Localized Gravitational
    Collapse*, supporting figures, and Python figure generator; see its
    `README.txt` for build details.
  - `common-temporal-boundary/`: *A Common Temporal Boundary for Cosmological
    and Black Hole Singularities*.
  - `interior-exterior-reconstruction/`: reconstruction manuscript and its
    supporting figure, `reconstruction.pdf`.
  - `lognormal-interior-exterior/`: *A Lognormal Interior and Its Exterior
    Gravity*, supporting PDF and PNG figure, and Python figure generator.
  - `rotor-entropy/`: weakly kicked rotor manuscript.
  - `white-holes-and-the-big-bang/`: white holes and cosmology note.
- `assets/images/`: standalone PNG illustrations.
- `experiments/`: runnable analyses of observations; start with the
  [GW150914 coincidence experiment](experiments/gw150914-coincidence/README.md).
- `notes/`: narrative outline and planning notes.
  - `interior-exterior-additional-context.md`: addendum to the lognormal
    manuscript on exterior gravity and information.

## Building

Run LaTeX from the relevant paper directory so relative figure paths resolve.
Use a LaTeX installation with the packages listed in each source. For example:

```sh
cd papers/rotor-entropy
pdflatex rotor-entropy.tex
pdflatex rotor-entropy.tex
```

The black hole interiors figure scripts require Python 3, NumPy, and Matplotlib.
Run `python make_figures.py` from `papers/black-hole-interiors/` to regenerate
its three publication figures.

The lognormal figure script requires Python 3, NumPy 2.0 or newer, SciPy,
and Matplotlib. Run `python make_lognormal_figure.py` from
`papers/lognormal-interior-exterior/` to regenerate its PDF and PNG figure.

The supplied paper PDFs and figure PDFs are intentionally included for version
control. Temporary LaTeX output, Python caches, and local environments are ignored.
Sources and supplied PDFs have been preserved; the PDFs have not been rebuilt
or checked for correspondence with the sources.
