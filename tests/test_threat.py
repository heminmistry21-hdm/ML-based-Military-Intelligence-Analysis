from military_intelligence.threat import classify_threat


def test_threat_boundaries():
    assert classify_threat(0, 2) == "LOW"
    assert classify_threat(1, 2) == "MEDIUM"
    assert classify_threat(5, 5) == "MEDIUM"
    assert classify_threat(6, 5) == "HIGH"


def test_negative_values_do_not_reduce_impact():
    assert classify_threat(-10, 4) == "MEDIUM"

