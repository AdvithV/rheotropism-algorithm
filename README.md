# Hyphal Rheotropism Analysis
### Computational Image Processing, Curvature-Based Filament Detection & Flow-Responsive Growth Quantification

**Research & Development | Python · Computer Vision · Scientific Computing · Image Analysis**

An experimental computational framework for reconstructing fungal filament networks, tracking hyphal growth, and quantifying directional responses to fluid flow in microfluidic environments.

**Researcher:** Advith Velamakanni  
**Lab:** Biofluids Laboratory, University of Massachusetts Amherst  
**Status:** Active development — preliminary Python backend and interactive synthetic-data proof of concept

---

## Overview

Fungal rheotropism describes how fungal growth responds to fluid flow. Quantifying this behavior requires identifying individual hyphae, resolving complex network structures, and measuring changes in growth direction across time-lapse microscopy images.

Traditional skeletonization pipelines operate primarily on binary image connectivity. While effective for isolated filaments, these approaches can produce artificial connections when hyphae overlap or grow in dense, branching networks.

This project investigates an alternative approach based on **differential image geometry, multiscale ridge detection, and temporal trajectory analysis**.

The long-term objective is a unified computational platform capable of transforming raw microscopy images into interpretable measurements of fungal morphology and directional growth.

## Technical Approach

### 1. Curvature-Based Ridge Detection

Rather than treating fungal structures exclusively as connected foreground pixels, the proposed method models grayscale microscopy images as a continuous intensity field:

**I(x, y)**

Spatial derivatives describe local intensity variations. The Hessian matrix captures second-order changes:

\[
H(I)=
\begin{bmatrix}
I_{xx} & I_{xy}\\
I_{xy} & I_{yy}
\end{bmatrix}
\]

Its eigenvalues characterize local intensity curvature, while its eigenvectors identify the corresponding principal directions.

For elongated filament-like structures, the cross-filament and longitudinal curvature responses can differ substantially, providing useful evidence for ridge detection and orientation estimation.

The approach combines these principles with multiscale filtering to accommodate variations in filament thickness and contrast.

### 2. Network Reconstruction and Intersection Analysis

A central research challenge is distinguishing genuine branching junctions from apparent intersections between independent hyphae.

The proposed framework investigates combining:

- Local ridge orientation and curvature continuity.
- Intensity-profile consistency.
- Geometric constraints on filament trajectories.
- Temporal information from successive microscopy frames.
- Confidence-aware handling of ambiguous intersections.

The objective is to reduce false network connectivity and preserve individual filament identities when supported by image evidence.

### 3. Temporal Hyphal Tracking

Successive microscopy frames provide information about filament extension, displacement, branching, and changes in growth direction.

Planned tracking functionality includes individual tip detection, trajectory association, growth-rate estimation, and uncertainty-aware handling of ambiguous matches.

### 4. Quantitative Rheotropism Analysis

For a tracked tip with displacement vector **Δp** and a known fluid-flow direction **f**, directional alignment can be characterized using:

\[
\cos(\theta)=
\frac{\Delta\mathbf{p}\cdot\mathbf{f}}
{\|\Delta\mathbf{p}\|\|\mathbf{f}\|}
\]

This provides a signed measure of directional growth relative to flow:

- **+1:** Growth parallel to flow.
- **0:** Growth perpendicular to flow.
- **−1:** Growth against flow.

With spatial and temporal calibration, the framework can also quantify growth speed and velocity components relative to flow.

These measurements are intended to support comparisons across time points, experimental conditions, and independent biological replicates.

## Interactive Visualization

An interactive synthetic-data prototype was developed to demonstrate the proposed analytical workflow.

Its interface includes:

- Animated fungal growth and color-coded hyphal trajectories.
- Pseudo-3D visualization of grayscale intensity.
- Visual comparisons of skeletonization and ridge-aware tracking.
- Adjustable fluid-flow direction.
- Directional histograms and alignment statistics.
- Growth-speed visualization and ambiguous-match indicators.

**The demonstration uses synthetic fungal data, not experimental microscopy images.** Its visualizations illustrate the intended analytical capabilities and are not evidence of validated real-image tracking.

The animation's original source has not yet been integrated into this repository.

## Current Implementation

The experimental Python foundation is available on the `starter/local-tiff-analysis` development branch.

| Component | Status |
|---|---|
| Local TIFF metadata inspection | Implemented |
| TIFF frame/channel selection for supported formats | Implemented |
| Multiscale ridge-enhancement preview | Implemented |
| Flow-alignment calculations for known tip coordinates | Implemented |
| Synthetic unit-test cases | Written; full test suite pending verification |
| Automatic hyphal tip detection | Planned |
| Crossing-aware identity tracking | Under investigation |
| Real-image rheotropism quantification | Not yet validated |
| Interactive frontend/backend integration | Planned |
| Machine-learning integration | Future research direction |

The current implementation uses Python, NumPy, SciPy, scikit-image, tifffile, Matplotlib, and pytest.

## Research Motivation

This project originated from limitations encountered while evaluating existing fungal-network analysis tools, including segmentation and skeletonization workflows.

The broader objective is to develop an **extensible, locally controlled analysis environment** that:

- Consolidates image preprocessing, tracking, measurement, and visualization.
- Supports reproducible and customizable experimental analyses.
- Makes individual trajectories and uncertain tracking decisions inspectable.
- Enables comparison with independently generated rheotropism measurements.
- Can be extended by future researchers without depending on a fixed external software workflow.

## Development Roadmap

**Phase I — Image Processing Foundation**
- Local TIFF integration.
- Multiscale ridge enhancement.
- Visualization and parameter evaluation.

**Phase II — Network Reconstruction**
- Centerline extraction.
- Filament tracing and intersection analysis.
- False-connection detection and quantitative validation.

**Phase III — Temporal Tracking**
- Hyphal tip detection.
- Frame-to-frame identity assignment.
- Growth-direction and speed measurements.

**Phase IV — Rheotropism Analysis**
- Flow-relative trajectory statistics.
- Experimental comparisons.
- Reproducible plots and structured data export.

**Phase V — Advanced Methods**
- Machine-learning-assisted segmentation and tracking.
- Confidence-aware network reconstruction.
- Scalable analysis of dense fungal colonies.

## Validation and Reproducibility

The framework is intended for scientific use only after validation against appropriate ground truth and independent reference measurements.

Planned evaluation metrics include centerline detection accuracy, false-bridge rate, tip-tracking error, identity-switch frequency, and angular measurement error.

**Current results are exploratory and should not be interpreted as validated experimental findings.**

## Data Privacy

Raw microscopy images and unpublished experimental datasets are excluded from version control and are intended to remain within authorized local research environments.

This repository contains software-development materials, not laboratory image datasets.

---

*Developed as an undergraduate research initiative at the University of Massachusetts Amherst, combining computational imaging, mathematical modeling, and experimental biofluid mechanics.*
