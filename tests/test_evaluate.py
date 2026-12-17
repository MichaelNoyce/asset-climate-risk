from asset_risk.evaluate import precision_recall


def test_precision_recall():
    assert precision_recall(["a", "b"], ["b", "c", "d", "e"]) == (0.5, 0.25)


def test_undefined_metrics():
    assert precision_recall([], ["a"]) == (None, 0.0)
    assert precision_recall(["a"], []) == (0.0, None)
