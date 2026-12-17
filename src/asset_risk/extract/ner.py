"""Address extraction using spaCy NER or libpostal, to compare with the regex baseline."""

from asset_risk.models import Address, Page


def extract_addresses(page: Page) -> list[Address]:
    raise NotImplementedError("NER extraction is not implemented yet: see extract/ner.py")
