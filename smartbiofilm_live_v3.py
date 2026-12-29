"""SmartBiofilm Live v3 — continuous-drag conceptual biofilm visualization.

Run:
    python -m pip install -r requirements.txt
    python -m streamlit run smartbiofilm_live_v3.py

SCIENTIFIC SCOPE
- This is an educational conceptual visualization, NOT a calibrated or validated
  model of the 2026 Water Research experiment.
- Slider values are normalized teaching indices (0–100), not measured oxygen
  flux, dissolved oxygen, antibiotic concentration, catalyst dose, or reactor data.
- Curves are illustrative spatial profiles across normalized biofilm depth.
- The green curve is a relative local treatment-potential index, NOT COD removal
  percentage or a prediction of the paper's experimental results.
- Slider movement is handled in the browser with JavaScript input events so the
  curves respond continuously while the mouse button remains held down.
- The application does NOT use AI or machine learning.
"""

from __future__ import annotations

import json

import numpy as np
import streamlit as st
import streamlit.components.v1 as components
from plotly.offline import get_plotlyjs

st.set_page_config(
    page_title="SmartBiofilm | Live conceptual simulation",
    page_icon="🧫",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# NumPy creates the normalized spatial positions across the biofilm.
depth = np.linspace(0.0, 1.0, 260).tolist()

# Bundle the Plotly.js library supplied by the installed Plotly Python package.
# This avoids relying on a separate CDN request when the app opens.
plotly_js = get_plotlyjs()

html = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  :root {
    color-scheme: dark;
    --bg: #0b1220;
    --panel: #111c2d;
    --panel2: #142237;
    --line: rgba(180, 200, 225, .14);
    --muted: #a8b7ca;
    --text: #eef5ff;
    --blue: #38bdf8;
    --orange: #fb8c73;
    --green: #34d399;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 14px 16px 10px;
    background: var(--bg);
    color: var(--text);
    font-family: Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
  }
  .wrap { max-width: 1280px; margin: 0 auto; }
  .head { display:flex; align-items:center; justify-content:space-between; gap:12px; margin-bottom:11px; }
  h1 { font-size: 23px; line-height:1.15; margin:0; font-weight:750; letter-spacing:-.4px; }
  .sub { color:var(--muted); font-size:12px; margin-top:4px; }
  .live { border:1px solid rgba(52,211,153,.35); color:#8ce8c5; background:rgba(52,211,153,.08); padding:6px 10px; border-radius:999px; font-size:11px; font-weight:650; white-space:nowrap; }
  .controls { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; margin:12px 0 8px; }
  .control { background:linear-gradient(145deg,var(--panel),var(--panel2)); border:1px solid var(--line); border-radius:13px; padding:11px 13px 10px; min-width:0; }
  .control-top { display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:8px; }
  .label { font-size:12px; font-weight:650; color:#e6effb; }
  .value { font-size:15px; font-weight:750; font-variant-numeric:tabular-nums; }
  .value.blue {color:var(--blue)} .value.orange {color:var(--orange)} .value.green {color:var(--green)}
  input[type=range] { width:100%; margin:0; cursor:ew-resize; accent-color:#8aa9c7; height:19px; touch-action:pan-y; }
  .range-hints { display:flex; justify-content:space-between; color:#8496ad; font-size:10px; margin-top:2px; }
  #chart { width:100%; height:430px; border:1px solid var(--line); border-radius:13px; overflow:hidden; background:rgba(17,28,45,.42); }
  .readouts { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:9px; margin-top:9px; }
  .readout { border:1px solid var(--line); border-radius:11px; padding:8px 11px; background:rgba(17,28,45,.78); }
  .readout .k { color:var(--muted); font-size:10px; }
  .readout .v { font-size:15px; font-weight:750; margin-top:2px; font-variant-numeric:tabular-nums; }
  .note { color:#93a4ba; font-size:10px; line-height:1.45; margin:9px 2px 0; }
  @media (max-width:760px) {
    body {padding:11px 10px 8px;}
    .controls {grid-template-columns:1fr; gap:7px;}
    .control {padding:9px 11px;}
    #chart {height:390px;}
    .readouts {gap:6px;}
    .readout {padding:7px;}
    .readout .v {font-size:13px;}
    h1 {font-size:20px;}
  }
</style>
<script>__PLOTLY_JS__</script>
</head>
<body>
<div class="wrap">
  <div class="head">
    <div>
      <h1>🧫 SmartBiofilm</h1>
      <div class="sub">Explore how operating conditions shape illustrative profiles across a membrane-supported biofilm.</div>
    </div>
    <div class="live">● LIVE DRAG UPDATES</div>
  </div>

  <div class="controls">
    <section class="control">
      <div class="control-top">
        <label class="label" for="oxygen">Oxygen supply index</label>
        <output class="value blue" id="oxygenValue" for="oxygen">75</output>
      </div>
      <input id="oxygen" type="range" min="0" max="100" step="1" value="75">
      <div class="range-hints"><span>Low</span><span>High</span></div>
    </section>
    <section class="control">
      <div class="control-top">
        <label class="label" for="antibiotic">Antibiotic load index</label>
        <output class="value orange" id="antibioticValue" for="antibiotic">65</output>
      </div>
      <input id="antibiotic" type="range" min="0" max="100" step="1" value="65">
      <div class="range-hints"><span>Low</span><span>High</span></div>
    </section>
    <section class="control">
      <div class="control-top">
        <label class="label" for="biofenton">Bio-Fenton support index</label>
        <output class="value green" id="biofentonValue" for="biofenton">55</output>
      </div>
      <input id="biofenton" type="range" min="0" max="100" step="1" value="55">
      <div class="range-hints"><span>Low</span><span>High</span></div>
    </section>
  </div>

  <div id="chart" aria-label="Interactive graph of oxygen availability, antibiotic stress and relative treatment potential across biofilm depth"></div>

  <div class="readouts">
    <div class="readout"><div class="k">O₂ at wastewater-facing side</div><div class="v" id="o2Readout" style="color:var(--blue)">—</div></div>
    <div class="readout"><div class="k">Antibiotic stress at membrane side</div><div class="v" id="abxReadout" style="color:var(--orange)">—</div></div>
    <div class="readout"><div class="k">Peak treatment-potential index</div><div class="v" id="potentialReadout" style="color:var(--green)">—</div></div>
  </div>
  <p class="note"><b>How to read:</b> oxygen enters from the membrane side; pollutants enter from the wastewater side. More oxygen generally supports the green profile; more antibiotic stress suppresses it; greater conceptual bio-Fenton support reduces the illustrative stress profile inside the biofilm.<br>
  <b>Scientific scope:</b> normalized teaching indices and illustrative spatial profiles only—not measured concentrations, oxygen flux, COD removal, experimental data, or a validated reactor model. No AI/ML is used.</p>
</div>

<script>
(() => {
  const depth = __DEPTH_JSON__;
  const colors = {blue:'#38bdf8', orange:'#fb8c73', green:'#34d399'};
  const el = (id) => document.getElementById(id);

  function calculate(oxygen, antibiotic, biofenton) {
    const o2In = oxygen / 100;
    const abxIn = antibiotic / 100;
    const bfIn = biofenton / 100;
    const o2Decay = 2.35 - 0.95 * o2In;
    const attenuation = 0.35 + 2.0 * bfIn;
    const oxygenProfile = [];
    const antibioticProfile = [];
    const substrateProfile = [];
    const rawActivity = [];

    for (const x of depth) {
      const o2 = o2In * Math.exp(-o2Decay * x);
      const abx = abxIn * Math.exp(-attenuation * (1 - x));
      const substrate = 0.10 + 0.90 * x;
      const biological = o2 * substrate * (1 - 0.88 * abx);
      const hybrid = 0.12 * bfIn * abxIn * o2 * substrate;
      oxygenProfile.push(100 * o2);
      antibioticProfile.push(100 * abx);
      substrateProfile.push(substrate);
      rawActivity.push(Math.max(0, biological + hybrid));
    }

    // Fixed illustrative reference scale: oxygen-rich, no-antibiotic baseline.
    let referencePeak = 0;
    for (let i = 0; i < depth.length; i++) {
      const reference = Math.exp(-1.40 * depth[i]) * substrateProfile[i];
      if (reference > referencePeak) referencePeak = reference;
    }
    const treatmentPotential = rawActivity.map(v => Math.max(0, Math.min(100, 100 * v / (referencePeak || 1))));
    const peak = Math.max(...treatmentPotential);

    return {
      oxygenProfile,
      antibioticProfile,
      treatmentPotential,
      endOxygen: oxygenProfile[oxygenProfile.length - 1],
      membraneAntibiotic: antibioticProfile[0],
      peakPotential: peak
    };
  }

  const chart = el('chart');
  const initial = calculate(75, 65, 55);
  const traces = [
    {x:depth, y:initial.oxygenProfile, type:'scatter', mode:'lines', name:'Oxygen availability', line:{color:colors.blue,width:3.5,shape:'spline',smoothing:1.1}, hovertemplate:'Depth: %{x:.2f}<br>Oxygen index: %{y:.1f}<extra></extra>'},
    {x:depth, y:initial.antibioticProfile, type:'scatter', mode:'lines', name:'Antibiotic stress remaining', line:{color:colors.orange,width:3.5,shape:'spline',smoothing:1.1}, hovertemplate:'Depth: %{x:.2f}<br>Antibiotic-stress index: %{y:.1f}<extra></extra>'},
    {x:depth, y:initial.treatmentPotential, type:'scatter', mode:'lines', name:'Relative treatment potential', line:{color:colors.green,width:4.2,shape:'spline',smoothing:1.15}, fill:'tozeroy', fillcolor:'rgba(52,211,153,.10)', hovertemplate:'Depth: %{x:.2f}<br>Relative treatment-potential index: %{y:.1f}<extra></extra>'}
  ];
  const layout = {
    paper_bgcolor:'rgba(0,0,0,0)', plot_bgcolor:'rgba(17,28,45,.18)',
    margin:{l:52,r:18,t:52,b:58}, height:430,
    hovermode:'x unified',
    legend:{orientation:'h',x:0.5,xanchor:'center',y:1.13,yanchor:'top',font:{size:11,color:'#dce8f7'}},
    font:{family:'Inter,system-ui,sans-serif',color:'#dce8f7',size:11},
    xaxis:{title:{text:'Position across biofilm',font:{size:11}},range:[0,1],tickvals:[0,.5,1],ticktext:['Membrane side · O₂ enters','Biofilm','Wastewater side · pollutants enter'],gridcolor:'rgba(160,174,192,.12)',zeroline:false},
    yaxis:{title:{text:'Relative teaching index (0–100)',font:{size:11}},range:[0,105],dtick:20,gridcolor:'rgba(160,174,192,.12)',zeroline:false},
    autosize:true
  };
  const config = {responsive:true,displayModeBar:false,scrollZoom:false};

  function showReadouts(p) {
    el('o2Readout').textContent = p.endOxygen.toFixed(1) + ' / 100';
    el('abxReadout').textContent = p.membraneAntibiotic.toFixed(1) + ' / 100';
    el('potentialReadout').textContent = p.peakPotential.toFixed(1) + ' / 100';
  }
  showReadouts(initial);

  Plotly.newPlot(chart, traces, layout, config).then(() => {
    let framePending = false;
    function refreshLive() {
      framePending = false;
      const oxygen = Number(el('oxygen').value);
      const antibiotic = Number(el('antibiotic').value);
      const biofenton = Number(el('biofenton').value);
      el('oxygenValue').textContent = oxygen;
      el('antibioticValue').textContent = antibiotic;
      el('biofentonValue').textContent = biofenton;
      const p = calculate(oxygen, antibiotic, biofenton);
      // Update all three traces in place. The HTML range input's `input` event
      // fires continuously while its thumb is dragged (not only on mouse-up).
      Plotly.restyle(chart, {y:[p.oxygenProfile,p.antibioticProfile,p.treatmentPotential]}, [0,1,2]);
      showReadouts(p);
    }
    function queueRefresh() {
      if (!framePending) {
        framePending = true;
        requestAnimationFrame(refreshLive);
      }
    }
    ['oxygen','antibiotic','biofenton'].forEach(id => {
      el(id).addEventListener('input', queueRefresh);
      // Also support keyboard changes and assistive technologies.
      el(id).addEventListener('change', queueRefresh);
    });
  });
})();
</script>
</body>
</html>"""

html = html.replace("__PLOTLY_JS__", plotly_js)
html = html.replace("__DEPTH_JSON__", json.dumps(depth))

components.html(html, height=690, scrolling=False)
