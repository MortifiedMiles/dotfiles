---
paths:
  - "**/*.{qgz,qgs,gpkg,geojson,shp,tif,tiff}"
  - "capstone-project/**/*"
  - "**/coastline*/**/*"
---

# Geospatial and thesis work

## Projections

- State the CRS explicitly at every step. Never let a tool pick one silently.
- Box-counting, length, and area measurements are meaningless in a geographic CRS
  (EPSG:4326). Reproject to an equal-area or local projected CRS -- for California,
  EPSG:3310 (NAD83 California Albers) -- before measuring anything.
- Record the CRS used in any reported figure. A fractal dimension computed in degrees is
  not comparable to one computed in metres.

## Method discipline

- A box-counting dimension needs its box-size range reported, and the r-squared of the
  log-log fit. A single D value with no fit quality is not a finding.
- Scale range must be justified: the lower bound by source data resolution, the upper by
  the extent of the feature. Say which.
- Shoreline data has a resolution. Measuring below it manufactures structure -- this is
  the whole point of the coastline paradox, so don't reproduce it accidentally.

## Repository hygiene

- Never commit `.gpkg`, `.shp`, or raster files over ~10 MB. Commit the script that
  downloads and derives them, plus a checksum.
- Keep a `data/README.md` naming each source, its NOAA/USGS product ID, the date pulled,
  and the processing steps. Provenance is part of the result.
- `.qgz` project files are XML and diff poorly but are worth committing; the layers they
  reference are not.
