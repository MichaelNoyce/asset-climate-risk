"""Flood exposure from Environment Agency data, which covers England only."""

from asset_risk.models import Asset, Exposure


def flood_exposure(assets: list[Asset], settings: dict) -> list[Exposure]:
    """TODO: point-in-polygon with geopandas.

    Reproject to British National Grid (EPSG:27700) first. Report sites outside England as
    'not covered', never as 'no exposure'.
    """
    raise NotImplementedError("Stage 5 (flood) is not implemented yet: see hazards/flood.py")
