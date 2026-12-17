"""Combine hazards into one exposure score per asset, listing the inputs used."""

from asset_risk.models import Exposure


def combine(exposures: list[Exposure]) -> dict:
    """TODO: choose and document a scoring rule, then call this from pipeline.run."""
    raise NotImplementedError("Scoring is not implemented yet: see score.py")
