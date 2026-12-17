"""Run the stages in order."""

from asset_risk import classify, geocode, report, scrape
from asset_risk.config import Company
from asset_risk.extract import regex
from asset_risk.hazards import flood, heat


def run(company: Company, settings: dict) -> None:
    # TODO: save each stage's output to data/processed/ so stages can be rerun alone.
    pages = scrape.fetch_pages(company, settings)
    addresses = [address for page in pages for address in regex.extract_addresses(page)]
    assets = classify.classify_assets(company, addresses, pages)
    assets = geocode.geocode_assets(assets)
    exposures = flood.flood_exposure(assets, settings) + heat.heat_exposure(assets, settings)
    report.write_reports(company, assets, exposures, settings)
