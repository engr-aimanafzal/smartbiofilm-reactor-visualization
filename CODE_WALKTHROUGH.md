# SmartBiofilm Live v3 — code walkthrough

## Libraries

- `streamlit`: serves the Python app.
- `streamlit.components.v1`: embeds the interactive HTML/JavaScript panel in Streamlit.
- `numpy`: creates 260 evenly spaced normalized positions across biofilm depth.
- `plotly.offline.get_plotlyjs`: obtains the Plotly.js bundle used to draw the chart in the browser.
- Python `json`: safely serializes the depth positions into the embedded HTML.

The browser-side code uses standard JavaScript and Plotly.js. It is not an AI or machine-learning model.

## Why the sliders now respond during dragging

The previous app used native `st.slider` controls. Those controls normally send their changed value to the Python app when the drag interaction is committed, so the chart appeared to update on release.

The live version uses HTML `<input type="range">` controls. Each listens to the browser's `input` event, which fires as the slider thumb moves. `requestAnimationFrame` groups rapid events into browser frames, and `Plotly.restyle` updates the three traces without rebuilding the complete chart.

## Main calculation

Let `x` be normalized position across the biofilm:

- `x = 0`: membrane side, where oxygen enters.
- `x = 1`: wastewater-facing side, where pollutants enter.

The slider inputs are normalized to 0–1 before calculations.

### Oxygen profile

`o2 = o2In * exp(-o2Decay * x)`

Oxygen is highest at the membrane boundary and decreases with distance into the biofilm.

### Remaining antibiotic-stress profile

`abx = abxIn * exp(-attenuation * (1 - x))`

Antibiotic stress is highest at the wastewater-facing boundary. A higher conceptual bio-Fenton support slider increases the assumed attenuation through the biofilm. This is a simplified teaching assumption, not measured degradation kinetics.

### Substrate profile

`substrate = 0.10 + 0.90 * x`

This simplified profile represents organic substrate availability increasing towards the wastewater-facing side.

### Relative treatment-potential profile

`biological = o2 * substrate * (1 - 0.88 * abx)`

`hybrid = 0.12 * bfIn * abxIn * o2 * substrate`

The two terms are combined and normalized to a fixed illustrative reference peak. The green curve is a relative local treatment-potential index, not COD removal percentage.

## How the curve updates

1. The user drags a slider.
2. The HTML range control fires its `input` event continuously.
3. `requestAnimationFrame` schedules a refresh on the next browser frame.
4. JavaScript recalculates the profile arrays.
5. `Plotly.restyle` updates the three curves in the existing graph.
6. The small numerical readouts update at the same time.

## Important scientific limitations

- The slider values are illustrative normalized indices, not measured concentrations or fluxes.
- The curve coefficients are chosen for teaching clarity; they are not fitted to the paper's data.
- The model does not explicitly simulate hydrogen peroxide generation, iron redox cycling, hydroxyl radicals, singlet oxygen, microbial population dynamics, COD kinetics or measured oxygen transfer.
- The model has not been validated against experimental data.
- No AI/ML algorithm, training data or predictive model is included.
