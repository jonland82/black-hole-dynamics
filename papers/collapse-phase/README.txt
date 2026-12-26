A Common Temporal Phase for Localized Gravitational Collapse - J. Landers

From this directory, with Python 3 and a standard TeX Live installation:
python -m pip install numpy matplotlib
python funnels.py
pdflatex collapse-phase.tex
pdflatex collapse-phase.tex

Both figure files are included for direct compilation. Figure 1 is a schematic. Figure 2 uses equations (9)-(12). The script checks numerical refinement of the sampled curve. No external data required.

The standalone supplement future-boundary.pdf develops the connected future
boundary argument and tests the homogeneous distance law with Pantheon+.
Compile from this directory with pdflatex future-boundary.tex twice.
The included residual plot and the data analysis are in
../../experiments/boundary-distances/ (see its README.md).

The research draft rotating-boundary.pdf compares the future chronological
boundaries of one-exterior Kerr-de Sitter and Schwarzschild-de Sitter domains.
It includes a zero-spin comparison and a lemma on changing the past of a
spacetime. Build with pdflatex rotating-boundary.tex twice (TikZ required).
