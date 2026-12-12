# Validation plan

**Status:** Exploratory prototype. No real-image hyphal identity tracking or validated rheotropism inference.

## What the current starter can and cannot do

- Can inspect TIFF series axes, shape, dtype, and OME flag without sharing images.
- Can compute a multiscale Meijering ridge-response preview on a selected YX grayscale plane.
- Can calculate tip displacement and flow alignment **when two corresponding tip coordinates are already known**.
- Cannot yet detect tip identities, distinguish every crossing from a true branch, extract complete networks, or compute rheotropism from a raw TIFF.

## Required checks before making scientific claims

1. Test accuracy against synthetic images with known ridge centerlines and intersections.
2. Annotate a small permitted, representative set of real microscopy images locally.
3. Compare false bridges, precision/recall, tip detection, identity switches, and confidence calibration.
4. Use calibrated time and µm/pixel metadata, not demo defaults.
5. Explicitly define flow direction relative to each image's orientation and stage transformations.
6. For rheotropism, measure directed **tip movement across time**, not only axial orientation.
7. Compare independent experimental replicates and appropriate controls. Tracked tips within one colony are not automatically independent biological replicates.
8. Flag weak, zero, or ambiguous tip displacements; exclude uncertain tracks from validated summaries and report exclusions.

## Data handling

Process research data only on authorized local machines. Do not commit laboratory images, microscope metadata, derived outputs, or private datasets to public or private repositories without lab approval.
