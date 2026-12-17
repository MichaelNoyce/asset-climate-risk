"""Records passed between stages. Each keeps its source, so scores can be traced back."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    company: str
    url: str
    html: str


@dataclass(frozen=True)
class Address:
    text: str
    postcode: str
    source_url: str
    method: str  # "regex" or "ner"


@dataclass(frozen=True)
class Asset:
    asset_id: str
    company: str
    address: Address
    asset_type: str | None = None  # store, office, warehouse or other
    latitude: float | None = None
    longitude: float | None = None
    geocoder: str | None = None
    geocode_precision: str | None = None  # e.g. "postcode_centroid"


@dataclass(frozen=True)
class Exposure:
    asset_id: str
    hazard: str  # "flood" or "heat"
    value: str | float
    dataset: str
    dataset_version: str
