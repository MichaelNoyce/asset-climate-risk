"""Stage 1: fetch company pages, caching the raw HTML."""

from asset_risk.config import Company
from asset_risk.models import Page


def fetch_pages(company: Company, settings: dict) -> list[Page]:
    """Return a company's pages, from the cache where possible.

    TODO: check robots.txt, wait between requests, cache HTML in data/raw/.
    """
    raise NotImplementedError("Stage 1 (scrape) is not implemented yet: see scrape.py")
