# asset-climate-risk

From a company's website to per-asset flood and heat **exposure**, for sites in England.

> **Status: early development.** The package, CLI and tests are in place, but the pipeline stages
> are not implemented yet.

## Pipeline

```mermaid
flowchart LR
    A[Scrape] --> B[Extract addresses] --> C[Classify asset type] --> D[Geocode]
    D --> E[Overlay flood and heat] --> F[Table, summary and map]
```

Every result is designed to be traceable to its source page, geocoder and hazard dataset.

## Getting started

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync                     # add --all-extras for the scraping, ML and geospatial libraries
uv run asset-risk run --company example
```

The command currently stops at the first unimplemented stage.

```bash
uv run pytest
uv run ruff check .
uv run ruff format .
```

## Results

To be added: extraction precision and recall, classifier confusion matrix, geocoding match rate.

## Limitations

- This measures exposure to hazards. It is not a validated risk score: it ignores building
  vulnerability, asset value and financial impact.
- Environment Agency flood data covers England only.
- Postcode geocoding gives the centre of a postcode, not the building, so sites near a flood
  boundary may be misclassified.

## Data and licence

Code is under the [MIT licence](LICENSE). Data sources have their own licences: see
[data/README.md](data/README.md).
