"""Stage 6: per-asset table, company summary and interactive map."""

from asset_risk.config import Company
from asset_risk.models import Asset, Exposure


def write_reports(
    company: Company, assets: list[Asset], exposures: list[Exposure], settings: dict
) -> None:
    raise NotImplementedError("Stage 6 (report) is not implemented yet: see report.py")
