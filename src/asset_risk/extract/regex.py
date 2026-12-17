"""Baseline address extraction using UK postcodes."""

import re

from asset_risk.models import Address, Page

# Matches the general shape of a postcode; it does not check that the postcode exists.
POSTCODE = re.compile(r"\b([A-Z]{1,2}[0-9][A-Z0-9]?)\s*([0-9][A-Z]{2})\b", re.IGNORECASE)


def find_postcodes(text: str) -> list[str]:
    """Return postcodes in order of appearance, formatted like 'SW1A 1AA'."""
    return [f"{out} {inward}".upper() for out, inward in POSTCODE.findall(text)]


def extract_addresses(page: Page) -> list[Address]:
    """TODO: convert HTML to text, then keep the lines around each postcode."""
    raise NotImplementedError("Stage 2 (extract) is not implemented yet: see extract/regex.py")
