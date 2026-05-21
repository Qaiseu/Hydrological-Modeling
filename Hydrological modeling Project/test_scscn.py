"""
Test suite for the SCS-CN Runoff Calculation Module.

Run with: pytest test_scscn.py -v
"""

import pytest
from scscn_runoff import calculate_runoff


class TestSCSCNRunoff:
    """Test cases for the calculate_runoff function."""

    def test_zero_precipitation_returns_zero_runoff(self):
        """When P = 0, no runoff is possible regardless of CN."""
        result = calculate_runoff(P=0, CN=75)
        assert result == 0.0, "Zero precipitation should yield zero runoff"

    def test_precipitation_below_initial_abstraction(self):
        """When P < Ia, all rainfall is absorbed (runoff = 0)."""
        result = calculate_runoff(P=5, CN=80)
        assert result == 0.0, "Precipitation below Ia should yield zero runoff"

    def test_precipitation_equals_initial_abstraction(self):
        """When P = Ia, runoff is zero (no rainfall exceeds initial abstraction)."""
        CN = 80
        S = (25400 / CN) - 254
        Ia = 0.2 * S
        result = calculate_runoff(P=Ia, CN=CN)
        assert result == 0.0, "Precipitation equal to Ia should yield zero runoff"

    def test_normal_case_with_tolerance(self):
        """Normal case P=50, CN=80 should produce Q ≈ 13.8 mm."""
        result = calculate_runoff(P=50, CN=80)
        expected = 13.8
        tolerance = 0.5
        assert abs(result - expected) <= tolerance, (
            f"Expected Q ≈ {expected} (within ±{tolerance}), got {result:.4f}"
        )

    def test_impervious_surface_cn_100(self):
        """CN=100 behaves as impervious surface with maximum runoff."""
        result = calculate_runoff(P=100, CN=100)
        assert result > 0, "Impervious surface should produce runoff"
        assert result <= 100, "Runoff cannot exceed precipitation"

    def test_handles_cn_near_zero_safely(self):
        """CN near zero should not crash and return valid runoff."""
        result = calculate_runoff(P=50, CN=0.01)
        assert isinstance(result, float), "Should return a float"
        assert 0 <= result <= 50, "Runoff should be physically bounded"

    def test_runoff_never_exceeds_precipitation(self):
        """Q must never exceed P (physical constraint)."""
        test_cases = [
            (50, 75),
            (100, 85),
            (25, 60),
            (200, 95),
        ]
        for P, CN in test_cases:
            result = calculate_runoff(P=P, CN=CN)
            assert result <= P, (
                f"Runoff Q={result:.4f} exceeds precipitation P={P}"
            )

    def test_runoff_never_negative(self):
        """Q must never be negative."""
        test_cases = [
            (10, 50),
            (75, 90),
            (150, 30),
        ]
        for P, CN in test_cases:
            result = calculate_runoff(P=P, CN=CN)
            assert result >= 0.0, (
                f"Runoff Q={result:.4f} is negative for P={P}, CN={CN}"
            )

    def test_high_runoff_potential_watershed(self):
        """High CN values (e.g., urban) should produce significant runoff."""
        result = calculate_runoff(P=50, CN=95)
        assert result > 10, (
            f"High CN watershed should produce substantial runoff, got {result:.4f}"
        )

    def test_low_runoff_potential_watershed(self):
        """Low CN values (e.g., forest) should produce minimal runoff."""
        result = calculate_runoff(P=100, CN=30)
        assert result == 0.0, (
            f"Expected zero runoff because P < Ia, got {result:.4f}"
        )

    def test_invalid_cn_raises_error(self):
        """CN <= 0 should raise ValueError."""
        with pytest.raises(ValueError, match="CN must be in range"):
            calculate_runoff(P=50, CN=0)

    def test_invalid_cn_above_100_raises_error(self):
        """CN > 100 should raise ValueError."""
        with pytest.raises(ValueError, match="CN must be in range"):
            calculate_runoff(P=50, CN=101)

    def test_negative_precipitation_raises_error(self):
        """Negative precipitation should raise ValueError."""
        with pytest.raises(ValueError, match="P must be non-negative"):
            calculate_runoff(P=-10, CN=75)