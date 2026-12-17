"""Stage 3: label each asset as store, office, warehouse or other."""

from asset_risk.config import Company
from asset_risk.models import Address, Asset, Page


def classify_assets(company: Company, addresses: list[Address], pages: list[Page]) -> list[Asset]:
    """TODO: TF-IDF and logistic regression on page text.

    Split train and test data by company, so the model isn't rewarded for learning site templates.
    """
    raise NotImplementedError("Stage 3 (classify) is not implemented yet: see classify.py")
