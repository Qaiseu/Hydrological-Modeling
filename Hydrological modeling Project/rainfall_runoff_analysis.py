"""
Hydrological Analysis: Rainfall-Runoff Time Series

This script loads rainfall data from a CSV file, computes direct runoff using
the SCS-CN method, and visualizes both rainfall and runoff over time.

Run with: python rainfall_runoff_analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt
from scscn_runoff import calculate_runoff


def main():
    # Load rainfall data from CSV
    df = pd.read_csv("rainfall_data.csv")

    # Fixed Curve Number for analysis (CN = 80 represents moderate conditions)
    CN = 80

    # Compute runoff for each rainfall value
    # The SCS-CN method accounts for initial abstraction (Ia) - rainfall
    # below this threshold produces zero runoff due to interception and infiltration
    df["runoff_mm"] = df["rainfall_mm"].apply(lambda p: calculate_runoff(p, CN))

    # Print summary statistics
    print("=" * 50)
    print("Rainfall-Runoff Analysis Summary")
    print("=" * 50)
    print(f"Curve Number (CN): {CN}")
    print(f"Total Rainfall: {df['rainfall_mm'].sum():.2f} mm")
    print(f"Total Runoff: {df['runoff_mm'].sum():.2f} mm")
    print(f"Runoff Coefficient: {df['runoff_mm'].sum() / df['rainfall_mm'].sum():.3f}")
    print("=" * 50)

    # Create the plot
    fig, ax = plt.subplots(figsize=(12, 6))

    # Plot rainfall as a bar chart (better for precipitation visualization)
    ax.bar(df["time"], df["rainfall_mm"], width=0.8, color="steelblue", 
           alpha=0.6, label="Rainfall (mm)")

    # Plot runoff as a line overlay
    ax.plot(df["time"], df["runoff_mm"], "o-", color="darkred", 
            linewidth=2, markersize=5, label="Runoff (mm)")

    # Customize the plot
    ax.set_xlabel("Time (hours)", fontsize=12)
    ax.set_ylabel("Depth (mm)", fontsize=12)
    ax.set_title(f"Hydrological Analysis: Rainfall and Runoff Time Series (CN = {CN})", 
                 fontsize=14)
    ax.legend(loc="upper right", fontsize=11)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.set_xlim(-0.5, df["time"].max() + 0.5)
    ax.set_ylim(0, max(df["rainfall_mm"].max(), df["runoff_mm"].max()) * 1.1)

    # Add secondary y-axis label for emphasis
    ax.set_ylabel("Depth (mm)", fontsize=12)

    plt.tight_layout()
    plt.savefig("rainfall_runoff_timeseries.png", dpi=150, bbox_inches="tight")
    plt.show()

    # Display the computed data
    print("\nTime Series Data:")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()