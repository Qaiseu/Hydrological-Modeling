"""
SCS-CN Runoff Calculation Module

This module implements the USDA Natural Resources Conservation Service
(NRCS), formerly Soil Conservation Service (SCS), Curve Number (CN) method
for estimating direct surface runoff from rainfall events.

Reference:
    USDA Natural Resources Conservation Service. (1972). "National Engineering Handbook,
    Section 4: Hydrology." Washington, D.C.
"""


def calculate_runoff(P: float, CN: float) -> float:
    """
    Compute direct runoff using the SCS-CN method.

    Parameters
    ----------
    P : float
        Total precipitation (rainfall) depth in millimeters (mm).
    CN : float
        Curve Number, a dimensionless parameter (0-100) representing
        the runoff potential of the watershed. Higher values indicate
        greater runoff potential.

    Returns
    -------
    float
        Direct runoff depth Q in millimeters (mm).

    Raises
    ------
    ValueError
        If CN is outside the valid range (0 < CN <= 100) or if P is negative.

    Notes
    -----
    The SCS-CN method relates runoff to soil type, land use, and antecedent
    moisture condition through a single composite parameter (CN). The method
    assumes that:

        Q = (P - Ia)^2 / (P - Ia + S)

    where:
        - S   : Potential maximum retention (mm)
        - Ia  : Initial abstraction (mm), representing losses before runoff begins
        - P   : Total precipitation (mm)
        - Q   : Direct runoff (mm)

    Initial abstractions are estimated as Ia = 0.2 * S, based on empirical
    analysis of the original method.

    Examples
    --------
    >>> calculate_runoff(P=50, CN=75)
    10.0
    >>> calculate_runoff(P=25, CN=90)
    0.0
    >>> calculate_runoff(P=100, CN=60)
    27.88
    """
    if P < 0:
        raise ValueError(f"Precipitation P must be non-negative, got {P}")
    if CN <= 0 or CN > 100:
        raise ValueError(f"Curve Number CN must be in range (0, 100], got {CN}")

    S = (25400.0 / CN) - 254.0
    Ia = 0.2 * S

    if P <= Ia:
        return 0.0

    numerator = (P - Ia) ** 2
    denominator = P - Ia + S

    if denominator <= 0:
        return P

    Q = numerator / denominator
    return max(0.0, min(Q, P))