"""
Interactive SCS-CN Runoff Calculator

Interactive matplotlib plot with sliders for Rainfall (P) and Curve Number (CN).
Runoff (Q) is computed dynamically using calculate_runoff from scscn_runoff.py.

Run with: python interactive_runoff.py
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from scscn_runoff import calculate_runoff


def main():
    # Initial parameter values
    P_init = 50
    CN_init = 80

    # Compute initial runoff
    Q_init = calculate_runoff(P_init, CN_init)

    # Rainfall range for the curve display
    P_range = np.linspace(0, 150, 300)

    # Create figure and axis layout
    fig, ax = plt.subplots(figsize=(10, 6))
    plt.subplots_adjust(bottom=0.28, left=0.1, right=0.95)

    # Plot the rainfall-runoff curve for the initial CN
    runoff_curve = np.array([calculate_runoff(p, CN_init) for p in P_range])
    (curve_line,) = ax.plot(P_range, runoff_curve, "b-", linewidth=2, label=f"CN = {CN_init}")

    # Plot the current operating point
    (point,) = ax.plot(P_init, Q_init, "ro", markersize=10, label=f"P = {P_init} mm, Q = {Q_init:.2f} mm")

    # Add reference line (Q = P, i.e., all rainfall becomes runoff)
    ax.plot([0, 150], [0, 150], "k--", linewidth=0.8, alpha=0.4, label="Q = P (all runoff)")

    ax.set_xlabel("Rainfall P (mm)", fontsize=12)
    ax.set_ylabel("Runoff Q (mm)", fontsize=12)
    ax.set_title("Interactive SCS-CN Runoff Calculator", fontsize=14)
    ax.legend(loc="upper left", fontsize=10)
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.set_xlim(0, 150)
    ax.set_ylim(0, 150)

    # Rainfall slider
    ax_slider_P = plt.axes([0.12, 0.12, 0.78, 0.03])
    slider_P = Slider(
        ax=ax_slider_P,
        label="Rainfall P (mm)",
        valmin=0,
        valmax=150,
        valinit=P_init,
        valstep=0.5,
    )

    # Curve Number slider
    ax_slider_CN = plt.axes([0.12, 0.06, 0.78, 0.03])
    slider_CN = Slider(
        ax=ax_slider_CN,
        label="Curve Number CN",
        valmin=1,
        valmax=100,
        valinit=CN_init,
        valstep=1,
    )

    # Update function called when either slider changes
    def update(val):
        P = slider_P.val
        CN = slider_CN.val
        Q = calculate_runoff(P, CN)

        # Recompute runoff curve for this CN
        new_curve = np.array([calculate_runoff(p, CN) for p in P_range])
        curve_line.set_ydata(new_curve)
        curve_line.set_label(f"CN = {int(CN)}")

        # Update current point
        point.set_data([P], [Q])
        point.set_label(f"P = {P:.1f} mm, Q = {Q:.2f} mm")

        # Update title with S and Ia values for educational display
        if CN > 0:
            S_val = (25400.0 / CN) - 254.0
            Ia_val = 0.2 * S_val
            info = f"CN={int(CN)}  |  S={S_val:.1f} mm  |  Ia={Ia_val:.1f} mm  |  Q={Q:.2f} mm"
            ax.set_title(f"Interactive SCS-CN Runoff Calculator\n{info}", fontsize=13)

        ax.legend(loc="upper left", fontsize=10)
        fig.canvas.draw_idle()

    # Register the update function with both sliders
    slider_P.on_changed(update)
    slider_CN.on_changed(update)

    plt.show()


if __name__ == "__main__":
    main()