"""Stage 4: add coordinates to assets."""

from asset_risk.models import Asset


def geocode_assets(assets: list[Asset]) -> list[Asset]:
    """TODO: try postcodes.io, then Nominatim.

    Record the geocoder and precision, and keep failures so the match rate is honest.
    """
    raise NotImplementedError("Stage 4 (geocode) is not implemented yet: see geocode.py")
