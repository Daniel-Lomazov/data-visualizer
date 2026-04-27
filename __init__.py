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

__all__ = [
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
]


def plot_array(
    arr: np.ndarray,
    normalizer: MagnitudeNormalizer | None = None,
    combine_strategy: ColorCombineStrategy | None = None,
    show_values: bool = False,
) -> None:
    mapper = ComplexColorMapper(
        normalizer=normalizer,
        combine_strategy=combine_strategy,
    )
    plotter = ComplexArrayPlotter(mapper)
    plotter.plot(arr, show_values=show_values)

def get_array(n: int) -> np.ndarray:
    return RandomMatrixBuilder.build(n)

def get_diagonal_array(n: int, diag_values: np.ndarray | None = None) -> np.ndarray:
    return DiagonalMatrixBuilder.build(n, diag_values)

def get_unitary_array(n: int) -> np.ndarray:
    return UnitaryMatrixBuilder.build(n)

    

