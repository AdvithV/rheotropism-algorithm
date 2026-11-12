# Local pilot — getting started

This experimental starter runs on **your Windows computer** and does not transmit image data. The existing Claude animation is **not yet integrated**.

## Install

1. Install Python 3.11 or newer from python.org. During installation, ensure Python is available in PowerShell.
2. Install [GitHub Desktop](https://desktop.github.com/) and clone this private repository.
3. In GitHub Desktop, choose the `starter/local-tiff-analysis` branch to inspect this starter, then Repository → Open in Explorer. Open PowerShell in that folder.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest -q
```

If activation is restricted by policy, skip the activation step and run the environment's `python.exe` directly (e.g., `.\.venv\Scripts\python.exe -m pip install -e ".[dev]"`). No administrator access is required.

## Inspect your TIFF without uploading it

Keep the original microscopy files in a separate lab-data directory **outside the repository**. The app only reads your file.

```powershell
hyphal-analysis inspect "C:\path\to\your\OFNATest3.tif"
```

The output lists image axes, shape, dtype, number of series, and OME designation. Confirm the axes before attempting a ridge preview.

## Produce an exploratory ridge-response image

For an ordinary 2D grayscale `YX` TIFF:

```powershell
hyphal-analysis ridges "C:\path\to\your\OFNATest3.tif" --output "results\ridge_preview.png"
```

For a **TYX** time series, select an explicit frame using `--time 0` (zero-based). For **CYX**, select `--channel 0`. For **TCYX**, supply both. Z stacks and unknown axes are rejected rather than silently treated as time series.

```powershell
hyphal-analysis ridges "C:\path\to\series.ome.tif" --time 0 --channel 0 --output "results\ridge_preview.png"
```

`--dark-filaments` switches bright-ridge enhancement to dark-ridge enhancement when necessary. The command currently loads the selected TIFF series into memory, which can be costly for large stacks.

**Important:** This ridge map is *not* a filament identity track or a rheotropism estimate. It is a diagnostic image derived from local pixel intensities. No false-bridge claims should be made without validation.

## Mathematical convention

Image x increases rightward; image y increases downward. Flow angle is degrees **counterclockwise from rightward** in Cartesian coordinates (so image-up corresponds to +90°). Given two known corresponding tip positions, `measure_displacement` computes speed and signed alignment in this convention. It cannot detect or match those tips on its own.

## Integration plan

1. Preserve the existing Claude animation source under `frontend/` after export.
2. Expose these local Python computations through an API that listens only on localhost, with no outside uploads.
3. Audit current animation calculations and map true measured results to the UI.
4. Implement segmentation, tip detection, temporal matching and uncertainty estimates.
5. Validate against synthetic ground truth and authorized annotated microscopy before scientific use.

See [the validation plan](VALIDATION.md).
