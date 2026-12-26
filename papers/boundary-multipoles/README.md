# Global Boundary Constraints on Interior Deformation and Exterior Black Hole Multipoles

[Read the paper](boundary-multipoles.pdf) or [open the LaTeX source](boundary-multipoles.tex).
The draft connects the [reconstruction paper](../interior-exterior-reconstruction/)
and [future boundary studies](../collapse-phase/).

From this directory, the two supplied figure PDFs allow direct compilation.

    pdflatex boundary-multipoles.tex
    pdflatex boundary-multipoles.tex

To run the symbolic checks and regenerate both figures before compilation, use

    python -m pip install numpy sympy matplotlib
    python checks.py

The checks cover the chosen Kerr branch, intrinsic horizon curvature and its
integral, the leading aligned-spin phase correction, and the component relation.
The script uses central values from [the GW241011 publication](https://doi.org/10.3847/2041-8213/ae0d54)
for a scale example. It does not read detector strain or estimate a posterior.

The proposed boundary scalar and matching rule are additional hypotheses.
The Kerr identities do not require them. A universal local coupling can give
the same mass dependence without common boundary membership.
