from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import hsv_to_rgb

from mapper import ComplexColorMapper


_PLOT: Any = plt


class ComplexArrayPlotter:
    def __init__(self, mapper: ComplexColorMapper | None = None):
        self.mapper = mapper or ComplexColorMapper()

    def plot(
        self,
        arr: np.ndarray,
        title: str | None = None,
        show_values: bool = True,
    ) -> None:
        z = np.asarray(arr)
        rgb = self.mapper.to_rgb(z)
        mag = np.abs(z)

        _, axes = _PLOT.subplots(
            1,
            3,
            figsize=(8, 3.4),
            gridspec_kw={"width_ratios": [10, 1, 1]},
            squeeze=False,
        )
        axes = axes[0]

        ax_main, ax_phase, ax_mag = axes

        ax_main.imshow(rgb, interpolation="nearest")
        ax_main.set_xticks([])
        ax_main.set_yticks([])
        ax_main.set_title(title or "Complex Array")

        if show_values and z.shape[0] <= 12 and z.shape[1] <= 12:
            self._draw_values(ax_main, z)

        self._draw_phase_bar(ax_phase)
        self._draw_magnitude_bar(ax_mag, mag)

        _PLOT.tight_layout()
        _PLOT.show()

    def _draw_values(self, ax: Any, z: np.ndarray) -> None:
        for i in range(z.shape[0]):
            for j in range(z.shape[1]):
                value = z[i, j]
                label = f"{value.real:.2g}\n{value.imag:+.2g}i"
                ax.text(
                    j,
                    i,
                    label,
                    ha="center",
                    va="center",
                    fontsize=8,
                    color="white",
                    bbox=dict(facecolor="black", alpha=0.45, edgecolor="none"),
                )

    def _draw_phase_bar(self, ax: Any) -> None:
        n = 256
        phase = np.linspace(np.pi, -np.pi, n)
        hue = (phase / (2 * np.pi)) % 1.0

        hsv = np.stack([hue, np.ones_like(hue), np.ones_like(hue)], axis=-1)
        rgb = hsv_to_rgb(hsv).reshape(n, 1, 3)

        ax.imshow(rgb, aspect="auto", origin="upper")
        ax.set_title("arg")
        ax.set_xticks([])
        ax.set_yticks([0, n // 2, n - 1])
        ax.set_yticklabels([r"$\pi$", "0", r"$-\pi$"])

    def _draw_magnitude_bar(self, ax: Any, mag: np.ndarray) -> None:
        n = 256
        m_max = np.nanmax(mag)

        if not np.isfinite(m_max) or m_max <= 0:
            m_max = 1.0

        values = np.linspace(m_max, 0, n)
        mag_norm = np.clip(self.mapper.normalizer(values), 0.0, 1.0)

        rgb = self.mapper.combine_strategy.magnitude_bar_rgb(mag_norm)

        ax.imshow(rgb, aspect="auto", origin="upper")
        ax.set_title("|z|")
        ax.set_xticks([])
        ax.set_yticks([0, n // 2, n - 1])
        ax.set_yticklabels([f"{m_max:.2g}", f"{m_max / 2:.2g}", "0"])