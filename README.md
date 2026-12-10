# Rheotropism Algorithm — local analysis of fungal hyphae (rheotropism research tool)

Status: **experimental local TIFF analysis + configurable skeleton/graph-counting controls**. See `docs/AUDIT.md` for the implemented features and remaining validation limits.

**Privacy:** the server binds to `127.0.0.1` only, rejects other Host headers, loads no CDN/fonts/analytics, and makes no outgoing requests. TIFFs you pick are copied to a temp folder on this computer and deleted when you load another dataset or stop the server. Never commit data: `.gitignore` excludes TIFF/ND2/CZI/LIF, `data/`, `results/`, CSVs, caches and secrets.

## Windows install (no MATLAB)
1. Install Python 3.10+ from python.org (tick *Add python.exe to PATH*).
2. Double-click `setup_windows.bat` (creates `.venv`, installs `requirements.txt`).
3. Double-click `run_windows.bat`; the app opens at http://127.0.0.1:8765/ (close the window to stop).
4. Optional: `run_tests_windows.bat`. Browser tests need `playwright install chromium` once; they skip otherwise.

## Using real TIFFs (tab "4 · Real TIFF (local)")
* **Load** one file (single frame, multipage, OME-TIFF, ImageJ stack, RGB) or several single-time files; for several files choose natural filename order, selection order, or a custom 1-based list (e.g. `3,1,2`).
* **Axes:** letters come from TIFF metadata (T time, Z slice, C channel). A Z-stack is never treated as time. Any axis with unknown meaning (e.g. a plain multipage file) must be declared by you as time / z / channel. Z can be a slice or a max/mean projection.
* **Multi-frame navigation:** the main toolbar and the TIFF-specific frame slider stay synchronized. Previous/next, play/restart, and speed navigate a time-axis TIFF. After the first *Run analysis*, frame changes automatically rerun the current image analysis on the selected frame. This is per-frame analysis, not tip-identity tracking.
* **Calibration:** µm/px and frame interval start as NOT SET. Metadata values are offered via *use as calibration* but never applied automatically. Without µm/px, everything is in pixels and no calibrated speed is computed.
* **Flow φ:** mathematical convention, degrees counter-clockwise from +x with **y up** (screen right = 0°, screen up = 90°). Image rows run downward; the backend converts.
* **Filaments** bright/dark/auto, scales σ (px), background σ, thresholds k_lo/k_hi (robust-σ units), minimum component size, ROI (drag on the image or type `x0,y0,x1,y1`, y down). The main-toolbar Smoothing σ and Sensitivity controls are linked to the three Hessian scales and hysteresis thresholds in Tab 4.
* **Skeleton controls:** Zhang (default) or Lee skeletonization; optional terminal-spur pruning (default 0 px/off); optional minimum branch length for the reported count (default 0 px, so all branches count). The defaults preserve the original Zhang skeletonization with no pruning or count cutoff.
* **Graph-based structure summary:** network components, terminal tips, junction nodes, branch-segment count and branch lengths. A branch segment is a skeleton path between endpoints and junction clusters. This is a topology-derived count, **not a validated count of biologically independent hyphae**: touching or crossing structures can still merge in the binary mask. Inspect the centerline and junction overlays before interpreting the number.
* **Output:** ridge-response map, binary segmentation mask, skeleton-only view, orientation map (hue = axial angle), centerline candidates, tip and junction candidates, axial orientation histogram, ⟨cos 2(θ−φ)⟩ (axial alignment with the flow *axis*), CSV export (local download).
* Multi-frame files can be navigated and analyzed one frame at a time. The program does **not** yet link tip identities across frames; tip displacement, growth speed and directed rheotropism are therefore not computed.
* Meijering remains an independent visual comparison layer; it does not replace the Hessian segmentation or skeleton by default.
* Not a TIFF reader for ND2/CZI/LIF: export to TIFF/OME-TIFF first.

Make small synthetic test files: `python tools/make_synthetic_tiffs.py` (writes `sample_data/`, git-ignored).

## Layout
`backend/hyphae/` (`tiffio.py` axes & metadata, `ridge.py` Hessian/ridge and skeleton graph pipeline, `synth.py`, `server.py`), `backend/tests/`, `frontend/index.html` (original demo + tab 4) and `tiff_panel.js`, `docs/AUDIT.md`.

## Validation status
The current automated suite includes known-geometry synthetic checks for isolated filaments, Y-shaped branching, disconnected components, spur pruning, TIFF round-tripping, intermediate mask/skeleton outputs, and frame-by-frame analysis of a multi-frame TIFF. Latest local run: **44 passed, 3 skipped**. The skipped tests are browser-based Playwright checks because the managed browser runtime could not be launched in this environment.

This is still an exploratory analysis tool. The graph counter has not yet been benchmarked against manually annotated real microscopy images, and dense-colony crossing resolution, temporal tracking, and directed rheotropism remain future work. Do not treat the branch-segment count as a definitive biological hypha count until it has been validated against annotated lab images.
