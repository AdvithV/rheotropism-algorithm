# Changelog

## 0.2.0-dev — configurable skeleton and graph-based structure counts

- Added graph-based skeleton summaries: network components, branch segments, terminal tips, junction clusters, and branch lengths.
- Added Zhang (default) / Lee skeletonization selection.
- Added optional terminal-spur pruning (default off) and minimum branch-length filtering for the reported count (default off).
- Preserved the existing default skeletonization behavior and the synthetic demonstration.
- Added synthetic tests for isolated filaments, Y-shaped branching, disconnected components, spur pruning, and API integration.
- Important limitation: branch segments are topology-derived estimates, not validated identities of biologically independent hyphae; crossings remain unresolved.


## 2026-12-09 — Real TIFF frame controls and skeleton diagnostics
- Connected the main toolbar frame slider, Previous/Next, Play/Restart, and Speed controls to the real TIFF time axis. The TIFF-specific frame slider stays synchronized with the main slider.
- After the first Run analysis, changing the selected time frame automatically reruns the same processing settings on that frame; frame requests are debounced and stale responses are ignored.
- Connected the top Smoothing σ and Sensitivity controls to the real-image Hessian scale triplet and hysteresis thresholds. Synthetic-only scenario/identity/heuristic controls remain available in the synthetic tabs and are hidden in the real-TIFF tab.
- Added separate binary-segmentation-mask and skeleton-only image layers to distinguish ridge/threshold errors from skeletonization errors.
- Added API and regression tests for mask/skeleton exports and multi-frame TIFF per-frame analysis.
- Validation: 44 passed, 3 skipped; Python compilation and JavaScript syntax checks passed. Live Playwright browser interaction was not available in the managed environment.
