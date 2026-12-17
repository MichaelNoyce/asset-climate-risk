"""Heat exposure from UKCP18 or CMIP6 daily maximum temperature."""

from asset_risk.models import Asset, Exposure


def heat_exposure(assets: list[Asset], settings: dict) -> list[Exposure]:
    """TODO: mean days per year above the threshold, for the baseline and future periods."""
    raise NotImplementedError("Stage 5 (heat) is not implemented yet: see hazards/heat.py")
