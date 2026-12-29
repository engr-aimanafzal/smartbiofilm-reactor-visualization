# SmartBiofilm

**An interactive conceptual visualization of conditions across a membrane-supported biofilm.**

SmartBiofilm is a small Python-based web application for exploring how oxygen availability, antibiotic stress, and conceptual bio-Fenton support can influence illustrative profiles across a membrane biofilm. Users can adjust three controls and observe the plotted curves respond continuously while a slider is being dragged.

The application was developed as an educational companion to the study of oxygen-based membrane biofilm reactors and hybrid bio-Fenton treatment. It is intended to support explanation and discussion of the treatment concept; it does not reproduce the researchers' experimental reactor or results.

## What the application shows

The graph displays three normalized spatial profiles:

- **Oxygen availability:** an illustrative profile that starts at the membrane side and decreases across the biofilm.
- **Antibiotic stress remaining:** an illustrative profile that enters from the wastewater-facing side. The bio-Fenton support control changes the assumed attenuation of this profile.
- **Relative treatment potential:** a conceptual index combining the oxygen profile, a simplified substrate-availability profile, antibiotic stress, and an illustrative hybrid-support contribution.

The three controls are:

1. **Oxygen supply index**
2. **Antibiotic load index**
3. **Bio-Fenton support index**

The horizontal axis represents normalized position across the biofilm, from the membrane side (`0`) to the wastewater-facing side (`1`). The vertical axis shows normalized teaching indices from `0` to `100`.

## Interactive behaviour

The controls are browser-based HTML range sliders. Their continuous `input` events trigger JavaScript calculations in the browser, and Plotly updates the existing graph traces as the slider thumb moves. This provides live visual feedback without waiting for a Streamlit rerun after the slider is released.

## Technology

- **Python** — application setup and numerical preparation
- **Streamlit** — serves the application
- **NumPy** — creates the normalized biofilm-depth grid
- **Plotly** — displays the interactive curves
- **JavaScript** — recalculates the illustrative profiles and updates the graph during slider movement

## Run locally

Open a terminal in the project folder and install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python -m streamlit run smartbiofilm_live_v3.py
```

Streamlit will provide a local address, usually `http://localhost:8501`.

## Deploy with Streamlit Community Cloud

1. Upload `smartbiofilm_live_v3.py`, `requirements.txt`, and `README.md` to the root of a GitHub repository.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), create a new app and connect the repository.
3. Select the `main` branch (or the branch containing the files).
4. Set the app's main file path to `smartbiofilm_live_v3.py` and deploy.

## Scientific scope and limitations

SmartBiofilm is an **educational conceptual visualization**, not a calibrated, validated, or predictive model of any published membrane biofilm reactor.

- Slider values are normalized teaching indices, not measured oxygen flux, dissolved oxygen, antibiotic concentration, catalyst dose, or experimental reactor data.
- The curves are illustrative spatial profiles across normalized biofilm depth; they do not represent changes over time.
- The green curve is a relative treatment-potential index. It is **not** COD-removal efficiency, antibiotic-removal efficiency, or a prediction of experimental performance.
- The equations use illustrative assumptions. They have not been fitted to or validated against experimental measurements.
- The application does not explicitly model membrane gas-transfer physics, microbial growth, hydrogen peroxide production, iron redox chemistry, radical reaction kinetics, or measured antibiotic degradation.
- The application uses deterministic equations. It does not implement artificial intelligence, machine learning, model training, or anomaly detection.

For these reasons, the curves should be used to explain qualitative relationships and stimulate discussion, not to make engineering design decisions or draw quantitative conclusions about reactor performance.

## Research context

The application is informed by the general treatment concept discussed in:

Li et al., “Embedding bio-Fenton in a hybrid membrane biofilm reactor enhances the treatment of antibiotic-contaminated saline water,” *Water Research* (2026). https://doi.org/10.1016/j.watres.2026.126327

The published study is the source of the research context. The equations and visual profiles in this application are independently constructed teaching illustrations and are not the study's experimental model or dataset.
