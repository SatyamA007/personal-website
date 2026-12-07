---
layout: page
pinned: true
title: State-Dependent Robust Output-Feedback MPC
description: Coupled estimation and tracking tubes for nonlinear MPC with state-dependent model error and measurement noise.
research_connection: >-
  Estimation and control under uncertainty provide foundations for reliable closed-loop BCIs. Applying these methods to a BCI remains a longer-term research objective.
img: /assets/img/projects/rompc/tube-comparison-thumbnail.png
category: "Safe & Intelligent Control"
importance: 3
selected: false
completed_on: "Remote collaboration · Imperial College London, 2026–Present"
github: https://github.com/satyam-aw/ROHMPC-State-Dependent-Uncertainty
project_pdf: /assets/pdf/rompc-working-draft-2026-12-06.pdf
project_keywords:
  - Robust output-feedback MPC
  - State estimation
  - State-dependent uncertainty
  - Measurement-noise bounds
  - Tube MPC
project_tools:
  - MATLAB
  - YALMIP
  - MOSEK
  - CasADi
project_resources:
  - label: Working draft · 6 December 2026
    url: /assets/pdf/rompc-working-draft-2026-12-06.pdf
  - label: MATLAB tube-propagation demo
    url: https://github.com/satyam-aw/ROHMPC-State-Dependent-Uncertainty/blob/master/research/state_dependent_bounds/run_dynamic_bound_demo.m
  - label: Recorded comparison data
    url: https://github.com/satyam-aw/ROHMPC-State-Dependent-Uncertainty/blob/master/research/state_dependent_bounds/results/20260910_211448/tube_comparison.csv
  - label: Upstream ROHMPC implementation
    url: https://github.com/dbenders1/rohmpc
  - label: Earlier quadratic-certificate study
    url: https://github.com/satyam-aw/ROHMPC-State-Dependent-Uncertainty/blob/master/research/state_dependent_bounds/LMI_RADIUS_DERIVATION.md
project_toc: true
project_toc_level: "2"
_styles: |
  .rompc-page { --rompc-muted-color: #626b75; }
  html[data-theme="dark"] .rompc-page { --rompc-muted-color: #b6bec7; }
  .rompc-page h2, .rompc-label { color: var(--global-theme-color); }
  .rompc-page h2 { margin-top: 2.25rem; }
  .rompc-note { border-left: 3px solid var(--global-theme-color); background: var(--global-card-bg-color); padding: 1rem 1.25rem; margin: 1.5rem 0; border-radius: 0 6px 6px 0; line-height: 1.65; }
  .rompc-theory p { margin: 0.75rem 0; }
  .rompc-theory p:last-child { margin-bottom: 0; }
  .rompc-technical { margin: 1rem 0 1.75rem; padding: 0.85rem 1rem; border: 1px solid var(--global-divider-color); border-radius: 6px; }
  .rompc-technical summary { cursor: pointer; color: var(--global-theme-color); font-weight: 500; }
  .rompc-technical p { margin: 0.75rem 0 0; line-height: 1.65; }
  .rompc-method { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; margin: 1.5rem 0; }
  .rompc-method-card { padding: 1rem; border: 1px solid var(--global-divider-color); border-radius: 6px; background: var(--global-card-bg-color); }
  .rompc-method-card strong { display: block; color: var(--global-theme-color); margin-bottom: 0.5rem; }
  .rompc-method-card p { font-size: 0.92rem; line-height: 1.6; margin: 0; }
  .rompc-speed { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); margin: 1.25rem 0; border: 1px solid var(--global-divider-color); border-radius: 6px; overflow: hidden; }
  .rompc-speed div { padding: 0.7rem 0.75rem; text-align: center; }
  .rompc-speed div + div { border-left: 1px solid var(--global-divider-color); }
  .rompc-speed .rompc-speed-fast { background: var(--global-card-bg-color); }
  .rompc-speed strong, .rompc-speed span { display: block; }
  .rompc-speed span { font-size: 0.85rem; color: var(--rompc-muted-color); margin-top: 0.15rem; }
  .rompc-figure { margin: 1.5rem 0; }
  .rompc-figure picture, .rompc-figure img { display: block; width: 100%; }
  .rompc-figure img { height: auto; background: #fff; border: 1px solid var(--global-divider-color); border-radius: 6px; padding: 0.5rem; }
  .rompc-figure figcaption { margin-top: 0.75rem; font-size: 0.88rem; line-height: 1.6; color: var(--rompc-muted-color); }
  .rompc-table { overflow-x: auto; margin: 1.25rem 0; }
  .rompc-table table { width: 100%; border-collapse: collapse; font-size: 0.93rem; line-height: 1.5; }
  .rompc-table th, .rompc-table td { padding: 0.75rem 0.65rem; border-bottom: 1px solid var(--global-divider-color); }
  .rompc-table th { background: var(--global-card-bg-color); }
  .rompc-table td:first-child { font-weight: 500; }
  .rompc-page .rompc-scope, .rompc-page .rompc-updated { font-size: 0.88rem; color: var(--rompc-muted-color); line-height: 1.65; }
  @media (max-width: 600px) {
    .rompc-method { grid-template-columns: minmax(0, 1fr); }
    .rompc-method-card { padding: 0.9rem 1rem; }
    .rompc-table table { font-size: 0.86rem; }
    .rompc-table th, .rompc-table td { padding: 0.65rem 0.4rem; }
    .rompc-speed div { padding: 0.6rem 0.35rem; }
    .rompc-speed span { font-size: 0.78rem; }
  }
---

<div class="rompc-page" markdown="1">

**Ongoing remote research under the guidance of Dr. Johannes Köhler at Imperial College London.**

Model accuracy and sensor reliability can vary with operating conditions. I study how robust model predictive control (MPC) can use local process-disturbance and measurement-noise bounds when an observer estimates the true state.

I have developed coupled estimation and tracking-error bounds, an output-feedback MPC formulation, and a recursive-feasibility and constraint-satisfaction analysis under explicit assumptions. The implementation reuses the metric and gains from the [ROHMPC codebase](https://github.com/dbenders1/rohmpc).

<div class="rompc-note"><strong class="rompc-label">Current scope</strong><br>The work combines a theoretical tube-MPC construction with a Falcon quadrotor tube-propagation illustration. The numerical study propagates error bounds under a prescribed speed profile; closed-loop MPC integration and evaluation remain ongoing work.</div>

## Why two coupled error bounds?

The controller acts on an estimated state. Its robustness margins therefore account for two errors: the gap between the true state and its estimate, bounded by the radius $r$, and the gap between that estimate and the nominal prediction, bounded by $s$.

The uncertainty bounds must cover every true state and applied input represented by these errors. This makes the radii part of the uncertainty calculation itself.

<div class="rompc-method" role="group" aria-label="Three ingredients of the proposed output-feedback tube formulation">
  <div class="rompc-method-card"><strong>Local uncertainty</strong><p>Bound process mismatch and observer-injected measurement noise over the predicted error cross-section.</p></div>
  <div class="rompc-method-card"><strong>Coupled radii</strong><p>Propagate estimation and tracking bounds jointly. Both radii affect which true states are possible and the uncertainty that must be enclosed.</p></div>
  <div class="rompc-method-card"><strong>Tightened constraints</strong><p>Use the two radii to tighten state and input constraints around the nominal prediction, with an estimation prior carried between updates.</p></div>
</div>

In the general formulation, the process bound $b_d(x,u)$ depends on state and input, and the measurement-noise contribution $b_\eta(x)$ depends on state. Their computable cross-section bounds, $\bar b_d$ and $\bar b_\eta$, enter the radius equations:

$$
\begin{aligned}
\dot r &= -\rho_o r+\bar b_d+\bar b_\eta,\\
\dot s &= -\rho s+\gamma r+\bar b_\eta.
\end{aligned}
$$

Process mismatch directly drives the estimation bound and affects the tracking bound through $\gamma r$. Measurement noise enters both equations. Larger error radii can enlarge the uncertainty cross-section and increase the bounds used in subsequent propagation.

The MPC construction jointly predicts the nominal trajectory and these radii. Its analysis uses tightening to keep the required interpolation segments inside the admissible set, and imposes terminal invariance on the augmented nominal state and radii.

<div class="rompc-note rompc-theory" id="theoretical-results">
  <strong class="rompc-label">Theoretical results in the working draft</strong>
  <p><strong>Lemma 1: Tube containment.</strong> Starting from valid initial error bounds, the coupled radius dynamics keep the estimation and tracking errors within their respective bounds, provided the predicted error cross-section stays admissible and the stated regularity, contraction, and uncertainty-bound conditions hold.</p>
  <p><strong>Theorem 1: Closed-loop properties.</strong> An initially feasible MPC problem, together with these conditions and compatible augmented terminal ingredients, gives recursive feasibility and robust constraint satisfaction.</p>
  <p class="rompc-scope">The Falcon study below illustrates the radius equations; verification of the full assumptions for an implemented controller remains outstanding. See the working draft for the <a href="{{ '/assets/pdf/rompc-working-draft-2026-12-06.pdf' | relative_url }}#page=5">containment lemma</a> and <a href="{{ '/assets/pdf/rompc-working-draft-2026-12-06.pdf' | relative_url }}#page=7">closed-loop theorem</a>.</p>
</div>

<details class="rompc-technical">
  <summary>Technical detail: path admissibility (Proposition 1)</summary>
  <p>Both interpolation segments used in the observer and tracking analysis lie inside the represented error cross-section. The MPC tightening keeps that whole cross-section inside the admissible state-input set, so both segments remain admissible. This does not require the admissible set to be convex.</p>
</details>

## Falcon tube-propagation illustration

The saved Falcon study uses a velocity-dependent process-disturbance model and **constant measurement noise**. It scales selected acceleration-disturbance components with speed while retaining the other process bounds. These local uncertainty sets are prescribed subsets of the global disturbance set.

I reused the offline metric and observer/feedback gains, selected contraction rates from numerical checks, and propagated the coupled radius ODEs under this nominal-speed profile:

<div class="rompc-speed" role="group" aria-label="Prescribed nominal-speed schedule">
  <div><strong>0 m/s</strong><span>0–8 seconds</span></div>
  <div class="rompc-speed-fast"><strong>2.5 m/s</strong><span>8–16 seconds</span></div>
  <div><strong>0 m/s</strong><span>16–32 seconds</span></div>
</div>

<figure class="rompc-figure">
  <picture>
    <source media="(max-width: 600px)" srcset="{{ '/assets/img/projects/rompc/tube-radii-mobile.svg' | relative_url }}">
    <img src="{{ '/assets/img/projects/rompc/tube-radii-desktop.svg' | relative_url }}" width="900" height="640" loading="lazy" alt="Estimation and tracking radii over 32 seconds. Solid blue curves use the state-dependent process bound and remain below the dashed orange global comparison. Both move toward the global comparison during the higher-speed interval from 8 to 16 seconds.">
  </picture>
  <figcaption>Replotted from the saved 10 September 2026 run. The shaded interval is the higher prescribed nominal speed. Both cases use the same metric, gains, contraction rates, noise bound, and initial radii.</figcaption>
</figure>

At 32 seconds, the state-dependent propagation gives a **7.37% smaller estimation radius** and a **7.10% smaller tracking radius** than its matching global comparison.

<div class="rompc-table" markdown="1">

| Radius at 32 s | Global bound | Local bound | Reduction |
| :------------- | -----------: | ----------: | --------: |
| Estimation $r$ |      0.10572 |     0.09793 |     7.37% |
| Tracking $s$   |      0.57673 |     0.53580 |     7.10% |

</div>

<p class="rompc-scope">The baseline is the global version of the same norm-based radius ODE. These are propagated bounds, and this comparison does not establish a tighter bound than the original ROHMPC quadratic observer certificate. The earlier quadratic-certificate calculation is retained separately in Appendix F of the working draft.</p>

## My contributions

- Reproduced the offline ROHMPC design using MATLAB, YALMIP, and MOSEK, and examined its metrics, gains, and constraint-tightening terms.
- Derived coupled norm-based estimation and tracking bounds for local process disturbance and state-dependent measurement noise.
- Developed the output-feedback MPC formulation and its recursive-feasibility and robust-constraint-satisfaction argument under stated regularity, certificate, and terminal assumptions.
- Implemented the Falcon radius-propagation studies, saved-data comparisons, and finite numerical checks using the reproduced design.

## Current status and next steps

The draft establishes the analytical properties under its stated assumptions. The Falcon study illustrates the radius equations with a synthetic uncertainty model. Finite Jacobian and nonlinear-error checks provide a numerical audit; continuous-domain certificate verification and validation of the smaller disturbance sets against data remain outstanding.

The reproduced global motor-input tightening leaves empty input intervals, so compatible terminal ingredients and a usable closed-loop MPC implementation still need to be constructed. Next steps include a stronger physically motivated uncertainty example and closed-loop evaluation.

The methods and proofs are available in the [working draft]({{ '/assets/pdf/rompc-working-draft-2026-12-06.pdf' | relative_url }}), with the [MATLAB propagation script](https://github.com/satyam-aw/ROHMPC-State-Dependent-Uncertainty/blob/master/research/state_dependent_bounds/run_dynamic_bound_demo.m) and [recorded comparison data](https://github.com/satyam-aw/ROHMPC-State-Dependent-Uncertainty/blob/master/research/state_dependent_bounds/results/20260910_211448/tube_comparison.csv) linked for reproduction.

<p class="rompc-updated">Updated 7 December 2026. Working draft dated 6 December 2026; numerical illustration from the saved September run.</p>

</div>
