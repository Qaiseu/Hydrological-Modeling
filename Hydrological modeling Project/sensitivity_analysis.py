"""
SCS-CN Sensitivity Analysis Script

This script performs a sensitivity analysis of runoff (Q) with respect to the
Curve Number (CN) parameter using the SCS-CN method.

The analysis demonstrates how varying CN affects direct runoff generation,
providing insight into watershed response characteristics.

Run with: python sensitivity_analysis.py
"""

import numpy as np
import matplotlib.pyplot as plt
from scscn_runoff import calculate_runoff


def main():
    # Fixed precipitation depth (mm)
    P_fixed = 50.0

    # CN values for sensitivity analysis
    # Range spans from moderate (60) to impervious (100)
    cn_values = np.array([60, 70, 80, 90, 95, 100])

    # Compute runoff for each CN value
    runoff_values = np.array([calculate_runoff(P_fixed, cn) for cn in cn_values])

    # =============================================================================
    # Plot 1: Runoff vs Curve Number (fixed precipitation)
    # =============================================================================
    # This plot illustrates the nonlinear relationship between CN and runoff.
    # Higher CN leads to higher runoff because CN represents runoff potential.
    # Lower CN leads to more infiltration, reducing surface runoff.

    fig1, ax1 = plt.subplots(figsize=(8, 5))

    ax1.plot(cn_values, runoff_values, "o-", color="steelblue", linewidth=2, markersize=8)

    ax1.set_xlabel("Curve Number (CN)", fontsize=12)
    ax1.set_ylabel("Runoff Q (mm)", fontsize=12)
    ax1.set_title(f"Runoff Sensitivity to Curve Number (P = {P_fixed} mm)", fontsize=14)
    ax1.grid(True, linestyle="--", alpha=0.7)
    ax1.set_xlim(55, 105)
    ax1.set_ylim(0, max(runoff_values) * 1.1)

    # Annotate key insight on the plot
    ax1.annotate(
        "Higher CN → Higher Runoff\n(More impervious conditions)",
        xy=(90, runoff_values[3]),
        xytext=(72, runoff_values[2]),
        fontsize=9,
        arrowprops=dict(arrowstyle="->", color="gray"),
        color="darkred",
    )

    # =============================================================================
    # Plot 2: Rainfall vs Runoff for multiple CN values
    # =============================================================================
    # This plot shows how different watershed conditions (represented by CN)
    # respond to varying rainfall amounts.
    #
    # The effect of Initial Abstraction (Ia):
    # - Ia = 0.2 * S represents losses before any runoff occurs
    # - For each CN, there is a threshold rainfall below which Q = 0
    # - Lower CN values have higher S and thus higher Ia, requiring more
    #   rainfall before runoff begins
    # - This simulates initial wetting and infiltration losses

    fig2, ax2 = plt.subplots(figsize=(8, 5))

    # Rainfall range from 0 to 100 mm
    rainfall_range = np.linspace(0, 100, 200)

    # CN values to compare
    # CN=60: Good condition (forest, permeable soils) - more infiltration
    # CN=80: Moderate condition (agricultural, mixed land use)
    # CN=95: Poor condition (urban, impervious surfaces) - less infiltration
    cn_curves = {"CN=60": 60, "CN=80": 80, "CN=95": 95}
    colors = {"CN=60": "forestgreen", "CN=80": "orange", "CN=95": "darkred"}

    for label, cn in cn_curves.items():
        runoff_curve = np.array([calculate_runoff(p, cn) for p in rainfall_range])
        ax2.plot(
            rainfall_range,
            runoff_curve,
            label=label,
            color=colors[label],
            linewidth=2,
        )

    ax2.set_xlabel("Rainfall P (mm)", fontsize=12)
    ax2.set_ylabel("Runoff Q (mm)", fontsize=12)
    ax2.set_title("Rainfall-Runoff Relationship for Different CN Values", fontsize=14)
    ax2.legend(loc="upper left", fontsize=10)
    ax2.grid(True, linestyle="--", alpha=0.7)
    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 100)

    # =============================================================================
    # Save combined plots
    # =============================================================================
    fig1.tight_layout()
    fig2.tight_layout()

    fig1.savefig("runoff_comparison.png", dpi=150, bbox_inches="tight")
    fig2.savefig("runoff_comparison.png", dpi=150, bbox_inches="tight")

    # Display plots
    plt.show()

    # Print summary table
    print("\n" + "=" * 50)
    print("SCS-CN Sensitivity Analysis Summary")
    print("=" * 50)
    print(f"\nFixed Precipitation: P = {P_fixed} mm\n")
    print(f"{'CN':<10} {'Runoff Q (mm)':<15}")
    print("-" * 25)
    for cn, q in zip(cn_values, runoff_values):
        print(f"{cn:<10} {q:<15.2f}")
    print("=" * 50)


if __name__ == "__main__":
    main()