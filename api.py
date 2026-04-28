from typing import Literal

import numpy as np

from normalizers import (
    MagnitudeNormalizer,
    RationalNormalizer,
    LinearNormalizer,
    LogNormalizer,
)

from strategies import (
    ColorCombineStrategy,
    ValueStrategy,
    SaturationStrategy,
    BothStrategy,
    PhaseOnlyStrategy,
    MagnitudeGrayStrategy,
)

from matrices import (
    RandomMatrixBuilder,
    DiagonalMatrixBuilder,
    UnitaryMatrixBuilder,
)

from mapper import ComplexColorMapper
from plotter import ComplexArrayPlotter

__version__ = "0.2.0"

__all__ = [
    "__version__",
    "MagnitudeNormalizer",
    "RationalNormalizer",
    "LinearNormalizer",
    "LogNormalizer",
    "ColorCombineStrategy",
    "ValueStrategy",
    "SaturationStrategy",
    "BothStrategy",
    "PhaseOnlyStrategy",
    "MagnitudeGrayStrategy",
    "RandomMatrixBuilder",
    "DiagonalMatrixBuilder",
    "UnitaryMatrixBuilder",
    "ComplexColorMapper",
    "ComplexArrayPlotter",
    "plot_array",
    "plot_arrays",
    "get_array",
    "get_diagonal_array",
    "get_unitary_array",
]


def plot_array(
    arr: np.ndarray,
    normalizer: MagnitudeNormalizer | None = None,
    combine_strategy: ColorCombineStrategy | None = None,
    show_values: bool = False,
    bar_orientation: Literal["vertical", "horizontal"] = "horizontal",
    show_individual_bars: bool = True,
    single_color_bar: bool = False,
) -> None:
    plot_arrays(
        arr,
        normalizer=normalizer,
        combine_strategy=combine_strategy,
        show_values=show_values,
        bar_orientation=bar_orientation,
        show_individual_bars=show_individual_bars,
        single_color_bar=single_color_bar,
    )


def plot_arrays(
    *arrays: np.ndarray,
    normalizer: MagnitudeNormalizer | None = None,
    combine_strategy: ColorCombineStrategy | None = None,
    show_values: bool = False,
    bar_orientation: Literal["vertical", "horizontal"] = "horizontal",
    show_individual_bars: bool = True,
    single_color_bar: bool = True,
) -> None:
    if not arrays:
        raise ValueError("plot_arrays requires at least one array")

    mapper = ComplexColorMapper(
        normalizer=normalizer,
        combine_strategy=combine_strategy,
    )
    plotter = ComplexArrayPlotter(mapper)
    plotter.plot_arrays(
        *arrays,
        show_values=show_values,
        bar_orientation=bar_orientation,
        show_individual_bars=show_individual_bars,
        single_color_bar=single_color_bar,
    )


def get_array(n: int) -> np.ndarray:
    return RandomMatrixBuilder.build(n)


def get_diagonal_array(
    n: int,
    diag_values: np.ndarray | None = None,
) -> np.ndarray:
    return DiagonalMatrixBuilder.build(n, diag_values)


def get_unitary_array(n: int) -> np.ndarray:
    return UnitaryMatrixBuilder.build(n)