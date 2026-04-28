from dataclasses import dataclass
from typing import Any, Literal

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import hsv_to_rgb

from mapper import ComplexColorMapper


_PLOT: Any = plt


@dataclass(frozen=True)
class LayoutSettings:
    figsize: tuple[float, float]
    left: float
    right: float
    top: float
    bottom: float
    wspace: float
    hspace: float
    bar_width_ratio: float
    bar_gap_ratio: float


class ComplexArrayPlotter:
    def __init__(self, mapper: ComplexColorMapper | None = None):
        self.mapper = mapper or ComplexColorMapper()

    def plot(
        self,
        arr: np.ndarray,
        title: str | None = None,
        show_values: bool = True,
        bar_orientation: Literal["vertical", "horizontal"] = "horizontal",
        show_individual_bars: bool = True,
        single_color_bar: bool = False,
    ) -> None:
        self._plot_arrays(
            [np.asarray(arr)],
            [title or "Complex Array"],
            show_values=show_values,
            bar_orientation=bar_orientation,
            show_individual_bars=show_individual_bars,
            single_color_bar=single_color_bar,
        )

    def plot_arrays(
        self,
        *arrays: np.ndarray,
        show_values: bool = False,
        bar_orientation: Literal["vertical", "horizontal"] = "horizontal",
        show_individual_bars: bool = True,
        single_color_bar: bool = False,
    ) -> None:
        if not arrays:
            raise ValueError("plot_arrays requires at least one array")

        arrays_list = [np.asarray(array) for array in arrays]
        titles = (
            ["Complex Array"]
            if len(arrays_list) == 1
            else [f"Array {index + 1}" for index in range(len(arrays_list))]
        )

        self._plot_arrays(
            arrays_list,
            titles,
            show_values=show_values,
            bar_orientation=bar_orientation,
            show_individual_bars=show_individual_bars,
            single_color_bar=single_color_bar,
        )

    def _plot_arrays(
        self,
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
        bar_orientation: Literal["vertical", "horizontal"],
        show_individual_bars: bool,
        single_color_bar: bool,
    ) -> None:
        use_shared_bars = single_color_bar
        show_individual_bars = show_individual_bars and not use_shared_bars

        if use_shared_bars:
            self._plot_with_shared_bars(arrays, titles, show_values, bar_orientation)
        elif show_individual_bars:
            self._plot_with_individual_bars(arrays, titles, show_values, bar_orientation)
        else:
            self._plot_without_bars(arrays, titles, show_values)

    def _plot_with_individual_bars(
        self,
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
        bar_orientation: Literal["vertical", "horizontal"],
    ) -> None:
        layout = self._layout_settings(
            len(arrays),
            layout="individual",
            bar_orientation=bar_orientation,
        )
        fig = _PLOT.figure(figsize=layout.figsize)

        if bar_orientation == "horizontal":
            grid = self._add_grid(
                fig,
                4,
                len(arrays),
                height_ratios=[10, 1, layout.bar_gap_ratio, 1],
            )
            main_axes = [fig.add_subplot(grid[0, panel_index]) for panel_index in range(len(arrays))]
            phase_axes = [fig.add_subplot(grid[1, panel_index]) for panel_index in range(len(arrays))]
            magnitude_axes = [fig.add_subplot(grid[3, panel_index]) for panel_index in range(len(arrays))]
        else:
            grid = self._add_grid(
                fig,
                1,
                3 * len(arrays),
                width_ratios=[10, layout.bar_width_ratio, layout.bar_width_ratio] * len(arrays),
            )
            main_axes = [fig.add_subplot(grid[0, panel_index * 3]) for panel_index in range(len(arrays))]
            phase_axes = [fig.add_subplot(grid[0, panel_index * 3 + 1]) for panel_index in range(len(arrays))]
            magnitude_axes = [fig.add_subplot(grid[0, panel_index * 3 + 2]) for panel_index in range(len(arrays))]

        magnitudes = self._draw_main_panels(
            main_axes,
            arrays,
            titles,
            show_values,
            reference_max=None,
        )
        self._draw_individual_bars(
            phase_axes,
            magnitude_axes,
            magnitudes,
            bar_orientation,
        )

        fig.subplots_adjust(
            left=layout.left,
            right=layout.right,
            top=layout.top,
            bottom=layout.bottom,
            wspace=layout.wspace,
            hspace=layout.hspace,
        )
        _PLOT.show()

    def _plot_without_bars(
        self,
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
    ) -> None:
        layout = self._layout_settings(len(arrays), layout="images_only")
        fig = _PLOT.figure(figsize=layout.figsize)
        grid = self._add_grid(
            fig,
            1,
            len(arrays),
            width_ratios=[10] * len(arrays),
        )

        main_axes = [fig.add_subplot(grid[0, panel_index]) for panel_index in range(len(arrays))]
        self._draw_main_panels(main_axes, arrays, titles, show_values, reference_max=None)

        fig.subplots_adjust(
            left=layout.left,
            right=layout.right,
            top=layout.top,
            bottom=layout.bottom,
            wspace=layout.wspace,
            hspace=layout.hspace,
        )
        _PLOT.show()

    def _plot_with_shared_bars(
        self,
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
        bar_orientation: Literal["vertical", "horizontal"],
    ) -> None:
        if bar_orientation == "horizontal":
            self._plot_with_shared_bars_horizontal(arrays, titles, show_values)
        else:
            self._plot_with_shared_bars_vertical(arrays, titles, show_values)

    def _plot_with_shared_bars_vertical(
        self,
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
    ) -> None:
        ncols = len(arrays) + 1
        layout = self._layout_settings(
            len(arrays),
            layout="shared",
            bar_orientation="vertical",
        )
        fig = _PLOT.figure(figsize=layout.figsize)
        grid = self._add_grid(
            fig,
            2,
            ncols,
            width_ratios=[10] * len(arrays) + [layout.bar_width_ratio],
            height_ratios=[10, 10],
        )

        reference_max = self._magnitude_max(arrays)
        main_axes = [fig.add_subplot(grid[:, panel_index]) for panel_index in range(len(arrays))]
        self._draw_main_panels(
            main_axes,
            arrays,
            titles,
            show_values,
            reference_max=reference_max,
        )

        self._draw_phase_bar(fig.add_subplot(grid[0, -1]), orientation="vertical")
        self._draw_magnitude_bar(
            fig.add_subplot(grid[1, -1]),
            reference_max,
            orientation="vertical",
        )

        fig.subplots_adjust(
            left=layout.left,
            right=layout.right,
            top=layout.top,
            bottom=layout.bottom,
            wspace=layout.wspace,
            hspace=layout.hspace,
        )
        _PLOT.show()

    def _plot_with_shared_bars_horizontal(
        self,
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
    ) -> None:
        ncols = len(arrays)
        layout = self._layout_settings(
            len(arrays),
            layout="shared",
            bar_orientation="horizontal",
        )
        fig = _PLOT.figure(figsize=layout.figsize)
        grid = self._add_grid(
            fig,
            4,
            ncols,
            height_ratios=[10, 1, layout.bar_gap_ratio, 1],
        )

        reference_max = self._magnitude_max(arrays)
        main_axes = [fig.add_subplot(grid[0, panel_index]) for panel_index in range(ncols)]
        self._draw_main_panels(
            main_axes,
            arrays,
            titles,
            show_values,
            reference_max=reference_max,
        )

        phase_ax = fig.add_subplot(grid[1, :])
        magnitude_ax = fig.add_subplot(grid[3, :])

        self._draw_phase_bar(phase_ax, orientation="horizontal")
        self._draw_magnitude_bar(magnitude_ax, reference_max, orientation="horizontal")

        fig.subplots_adjust(
            left=layout.left,
            right=layout.right,
            top=layout.top,
            bottom=layout.bottom,
            wspace=layout.wspace,
            hspace=layout.hspace,
        )
        _PLOT.show()

    def _draw_main_panels(
        self,
        axes: list[Any],
        arrays: list[np.ndarray],
        titles: list[str],
        show_values: bool,
        reference_max: float | None,
    ) -> list[np.ndarray]:
        magnitudes: list[np.ndarray] = []

        for ax, array, title in zip(axes, arrays, titles):
            magnitudes.append(
                self._draw_main_panel(
                    ax,
                    array,
                    title=title,
                    show_values=show_values,
                    reference_max=reference_max,
                )
            )

        return magnitudes

    def _draw_individual_bars(
        self,
        phase_axes: list[Any],
        magnitude_axes: list[Any],
        magnitudes: list[np.ndarray],
        bar_orientation: Literal["vertical", "horizontal"],
    ) -> None:
        for phase_ax, magnitude_ax, magnitude in zip(phase_axes, magnitude_axes, magnitudes):
            self._draw_phase_bar(phase_ax, orientation=bar_orientation)
            self._draw_magnitude_bar(
                magnitude_ax,
                self._magnitude_max([magnitude]),
                orientation=bar_orientation,
            )

    def _draw_main_panel(
        self,
        ax: Any,
        arr: np.ndarray,
        title: str,
        show_values: bool,
        reference_max: float | None,
    ) -> np.ndarray:
        z = np.asarray(arr)
        rgb = self.mapper.to_rgb(z, reference_max=reference_max)
        mag = np.abs(z)

        ax.imshow(rgb, interpolation="nearest")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(title)

        if show_values and z.shape[0] <= 12 and z.shape[1] <= 12:
            self._draw_values(ax, z)

        return mag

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

    def _draw_phase_bar(
        self,
        ax: Any,
        orientation: Literal["vertical", "horizontal"] = "vertical",
    ) -> None:
        n = 256
        phase = (
            np.linspace(-np.pi, np.pi, n)
            if orientation == "horizontal"
            else np.linspace(np.pi, -np.pi, n)
        )
        hue = (phase / (2 * np.pi)) % 1.0

        hsv = np.stack([hue, np.ones_like(hue), np.ones_like(hue)], axis=-1)
        if orientation == "horizontal":
            rgb = hsv_to_rgb(hsv).reshape(1, n, 3)
        else:
            rgb = hsv_to_rgb(hsv).reshape(n, 1, 3)

        ax.imshow(rgb, aspect="auto", origin="upper")
        ax.set_title("arg")
        if orientation == "horizontal":
            ax.set_xlabel("phase")
            ax.set_yticks([])
            ax.set_xticks([0, n // 2, n - 1])
            ax.set_xticklabels([r"$-\pi$", "0", r"$\pi$"])
        else:
            ax.set_xticks([])
            ax.set_yticks([0, n // 2, n - 1])
            ax.set_yticklabels([r"$\pi$", "0", r"$-\pi$"])

    def _draw_magnitude_bar(
        self,
        ax: Any,
        m_max: float,
        orientation: Literal["vertical", "horizontal"] = "vertical",
    ) -> None:
        n = 256
        if not np.isfinite(m_max) or m_max <= 0:
            m_max = 1.0

        values = (
            np.linspace(0, m_max, n)
            if orientation == "horizontal"
            else np.linspace(m_max, 0, n)
        )
        mag_norm = np.clip(self.mapper.normalizer(values), 0.0, 1.0)

        rgb = self.mapper.combine_strategy.magnitude_bar_rgb(mag_norm)

        if orientation == "horizontal":
            rgb = np.transpose(rgb, (1, 0, 2))

        ax.imshow(rgb, aspect="auto", origin="upper")
        ax.set_title("|z|")
        if orientation == "horizontal":
            ax.set_xlabel("magnitude")
            ax.set_yticks([])
            ax.set_xticks([0, n // 2, n - 1])
            ax.set_xticklabels(["0", f"{m_max / 2:.2g}", f"{m_max:.2g}"])
        else:
            ax.set_xticks([])
            ax.set_yticks([0, n // 2, n - 1])
            ax.set_yticklabels([f"{m_max:.2g}", f"{m_max / 2:.2g}", "0"])

    def _magnitude_max(self, arrays: list[np.ndarray]) -> float:
        magnitude_max = max(float(np.nanmax(np.abs(array))) for array in arrays)

        if not np.isfinite(magnitude_max) or magnitude_max <= 0:
            return 1.0

        return magnitude_max

    def _figure_size(
        self,
        array_count: int,
        *,
        layout: Literal["individual", "shared", "images_only"] = "individual",
        bar_orientation: Literal["vertical", "horizontal"] = "vertical",
    ) -> tuple[float, float]:
        return self._layout_settings(
            array_count,
            layout=layout,
            bar_orientation=bar_orientation,
        ).figsize

    def _layout_settings(
        self,
        array_count: int,
        *,
        layout: Literal["individual", "shared", "images_only"],
        bar_orientation: Literal["vertical", "horizontal"] = "vertical",
    ) -> LayoutSettings:
        panel_width = max(9.0 - 0.5 * (array_count - 1), 6.5)
        width = panel_width * array_count

        if layout == "images_only":
            return LayoutSettings(
                figsize=(width, 3.2 if array_count == 1 else 3.0),
                left=0.05,
                right=0.985,
                top=0.95,
                bottom=0.08,
                wspace=0.18,
                hspace=0.08,
                bar_width_ratio=1.0,
                bar_gap_ratio=0.0,
            )
        elif layout == "individual":
            base_height = 3.8 if array_count == 1 else 3.4
            return LayoutSettings(
                figsize=(width, base_height if bar_orientation == "vertical" else base_height * 1.65),
                left=0.05,
                right=0.985,
                top=0.95,
                bottom=0.08,
                wspace=0.18,
                hspace=0.12,
                bar_width_ratio=1.2,
                bar_gap_ratio=0.7 if bar_orientation == "horizontal" else 0.0,
            )
        else:
            width_scale = 0.88 if bar_orientation == "horizontal" else 1.0
            return LayoutSettings(
                figsize=(
                    width * width_scale,
                    6.2 if array_count == 1 and bar_orientation == "horizontal" else
                    6.0 if bar_orientation == "horizontal" else
                    5.4 if array_count == 1 else 5.0,
                ),
                left=0.05,
                right=0.985,
                top=0.95,
                bottom=0.08,
                wspace=0.18,
                hspace=0.5 if bar_orientation == "horizontal" else 0.1,
                bar_width_ratio=1.2,
                bar_gap_ratio=0.0 if bar_orientation == "horizontal" else 0.0,
            )

    def _add_grid(
        self,
        fig: Any,
        rows: int,
        cols: int,
        *,
        width_ratios: list[float] | None = None,
        height_ratios: list[float] | None = None,
    ) -> Any:
        return fig.add_gridspec(
            rows,
            cols,
            width_ratios=width_ratios,
            height_ratios=height_ratios,
        )
