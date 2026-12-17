"""Metrics for the README."""

from collections.abc import Hashable, Iterable


def precision_recall(predicted: Iterable[Hashable], actual: Iterable[Hashable]) -> tuple:
    """Return (precision, recall) over unique items; None where a metric is undefined.

    To score several pages at once, use (source_url, address) pairs as items.
    """
    predicted, actual = set(predicted), set(actual)
    correct = len(predicted & actual)
    precision = correct / len(predicted) if predicted else None
    recall = correct / len(actual) if actual else None
    return precision, recall


# TODO: add the classifier's confusion matrix and the geocoding match rate.
