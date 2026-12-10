import pytest

from main import build_market_snapshot


def test_build_market_snapshot_invalid_provider():
    with pytest.raises(ValueError, match="Unsupported provider"):
        build_market_snapshot(provider="invalid_source")
