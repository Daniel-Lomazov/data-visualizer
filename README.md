# Data Visualizer

Data Visualizer is a small Python project for generating and plotting complex-valued matrices as colorized images. It includes helpers for building sample matrices, normalizing magnitudes, combining phase and magnitude into RGB output, and rendering the result with Matplotlib.

## What It Does

- Generates random, diagonal, and unitary complex matrices.
- Maps complex values to RGB using pluggable normalizers and combine strategies.
- Plots the complex array alongside phase and magnitude bars.
- Can optionally overlay cell values for small arrays.

## Architecture

```mermaid
flowchart TD
	A[main.py] --> B[get_array]
	A --> C[plot_array]

	B --> D[matrices.py]
	D --> D1[RandomMatrixBuilder]
	D --> D2[DiagonalMatrixBuilder]
	D --> D3[UnitaryMatrixBuilder]

	C --> E[ComplexColorMapper]
	E --> F[normalizers.py]
	E --> G[strategies.py]
	C --> H[ComplexArrayPlotter]
	H --> I[Matplotlib figure]

	F --> F1[RationalNormalizer]
	F --> F2[LinearNormalizer]
	F --> F3[LogNormalizer]

	G --> G1[ValueStrategy]
	G --> G2[SaturationStrategy]
	G --> G3[BothStrategy]
	G --> G4[PhaseOnlyStrategy]
	G --> G5[MagnitudeGrayStrategy]
```

## Quick Start

Install the runtime dependencies:

```bash
pip install numpy matplotlib
```

Run the example from the repository root:

```bash
python main.py
```

## Example Usage

```python
from __init__ import get_array, plot_array

arr = get_array(50)
plot_array(arr)
```

You can also customize the rendering by choosing a different normalizer or combine strategy.

## Repository Layout

- `main.py`: example entry point.
- `__init__.py`: public API and convenience helpers.
- `matrices.py`: complex matrix builders.
- `normalizers.py`: magnitude normalization strategies.
- `strategies.py`: RGB combine strategies.
- `mapper.py`: complex-to-RGB conversion.
- `plotter.py`: Matplotlib rendering.

## Notes For Publishing

- Generated Python bytecode and IDE files are ignored by default.
- The `temp/` folder is treated as scratch space and is excluded from source control.
