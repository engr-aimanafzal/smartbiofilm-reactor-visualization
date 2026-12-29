# SmartBiofilm Live v3

A compact undergraduate-level conceptual visualization of three illustrative spatial profiles across a membrane-supported biofilm.

## What changed in v3?

The sliders are now HTML range inputs inside the Streamlit page. They listen to the browser's continuous `input` event and update the Plotly.js traces using `Plotly.restyle` while the slider thumb is being dragged. This avoids waiting for a Streamlit Python rerun after the user releases the mouse.

Python and Streamlit still serve the application. NumPy generates the normalized spatial depth grid. Plotly's bundled JavaScript draws the graph, while a small amount of JavaScript handles continuous browser-side slider interaction and recalculates the illustrative profiles.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run smartbiofilm_live_v3.py
```

## GitHub / Streamlit Community Cloud

Upload `smartbiofilm_live_v3.py`, `requirements.txt`, and this `README.md` to the root of a GitHub repository. In Streamlit Community Cloud, set the app file path to `smartbiofilm_live_v3.py`.

## Scientific scope and limitations

This is an educational conceptual visualization, not a calibrated or validated model of the 2026 *Water Research* experiment. Slider values are normalized teaching indices (0–100), not measured oxygen flux, dissolved oxygen, antibiotic concentration, catalyst dose or reactor data. Curves are illustrative spatial profiles across normalized biofilm depth. The green curve is a relative local treatment-potential index, not COD-removal percentage or a prediction of experimental results. The model does not simulate detailed hydrogen peroxide production, iron redox chemistry, radical kinetics, actual oxygen transfer or measured antibiotic degradation.

The app uses deterministic equations and does not contain AI, machine learning, model training or anomaly detection.

Research context: Li et al., “Embedding bio-Fenton in a hybrid membrane biofilm reactor enhances the treatment of antibiotic-contaminated saline water,” *Water Research* (2026), https://doi.org/10.1016/j.watres.2026.126327
