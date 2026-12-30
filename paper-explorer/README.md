# Black Hole Dynamics · Paper Explorer

[Open the explorer](https://jonland82.github.io/black-hole-dynamics/paper-explorer/) or serve the repository root with `python -m http.server 8000`. Adapted from Jonathan R. Landers’ [Finite Response Kernels explorer](https://jonland82.github.io/finite-response-kernels/paper-explorer/).

The page runs entirely in the browser. Select a numbered sphere to read a manuscript summary. Diamonds represent selected outside literature. Rotate by dragging, pinch or scroll to zoom, Shift-drag to pan, and press 0 to reset. Press / to browse five topic groups or search across them, or ? for controls. On a phone, tap the panel handle to change the reading area.

## Reading the connections

- Dashed arrows indicate selected references. This is a curated subset of the bibliographies.
- Solid lines indicate overlap in manuscript vocabulary at or above the chosen threshold. The map positions are arranged for readability.
- The similarity matrix compares every pair. Scores are cosine similarities of TF–IDF vectors derived from the local LaTeX manuscripts after heuristic removal of commands, equations, bibliographies and common words. Similarity does not establish physical agreement or proof dependence.
- The equations are selected excerpts or equivalent forms. The manuscripts give the assumptions and definitions.

## Updating the collection

Keep the stable string IDs in [papers.js](papers.js) aligned with the homepage and repository README. The final group is reserved for outside literature. Manuscript order controls the matrix and previous/next navigation. Use [literature.js](literature.js) for bibliography connections and selected pair explanations. After changing manuscripts or equation text, regenerate the static files from the repository root.

```sh
python -m pip install latex2mathml
python paper-explorer/render_math.py
python paper-explorer/similarity.py
```

[Scores and input hashes](scores.json) record the method, normalized source digests and token counts. Equation copy buttons use the original LaTeX. The browser displays precomputed MathML without a remote script.
