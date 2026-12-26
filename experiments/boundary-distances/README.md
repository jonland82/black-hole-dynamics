# Pantheon+ distance test

From the repository root, run

    python -m pip install numpy scipy matplotlib threadpoolctl
    python experiments/boundary-distances/fit.py

The first run downloads the corrected magnitudes and full statistical plus
systematic covariance from the [Pantheon+ release](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
The script verifies SHA-256 digests and caches the inputs under data/.
It writes results.json and residuals.pdf beside the script.

The calculation follows the [SN-only likelihood](https://github.com/PantheonPlusSH0ES/DataRelease/blob/82af1443540fa9e046c317545c9b93cbbad573f8/Pantheon%2B_Data/5_COSMOLOGY/cosmosis_likelihoods/Pantheon%2B_only_cosmosis_likelihood.py)
with a free magnitude offset. See [Brout et al.](https://arxiv.org/abs/2202.04077)
for the measured sample. The 1,590 rows above the redshift cut are light curves.
All fits use the unbinned covariance. The dust scan includes the flat and
infinite matter density limits. The reported tail probability applies only
to a fixed Einstein-de Sitter model with a fitted offset under Gaussian errors.

The [supplement](../../papers/collapse-phase/future-boundary.pdf) explains
why the closed expansion history has two possible futures with identical
likelihoods. Curvature is fixed by choice. The test assumes homogeneous
lines of sight and cannot determine the topology of a future boundary.
