from abc import ABC, abstractmethod
import numpy as np
from matplotlib.colors import hsv_to_rgb


class ColorCombineStrategy(ABC):
    @abstractmethod
    def compute_sv(self, mag_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        pass

    def magnitude_bar_rgb(self, mag_norm: np.ndarray) -> np.ndarray:
        saturation, value = self.compute_sv(mag_norm)
        hue = np.zeros_like(mag_norm)
        hsv = np.stack([hue, saturation, value], axis=-1)
        return hsv_to_rgb(hsv).reshape(len(mag_norm), 1, 3)


class ValueStrategy(ColorCombineStrategy):
    def __init__(self, saturation: float = 1.0):
        self.saturation = saturation

    def compute_sv(self, mag_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return np.full_like(mag_norm, self.saturation), mag_norm


class SaturationStrategy(ColorCombineStrategy):
    def __init__(self, value: float = 1.0):
        self.value = value

    def compute_sv(self, mag_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return mag_norm, np.full_like(mag_norm, self.value)


class BothStrategy(ColorCombineStrategy):
    def compute_sv(self, mag_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return mag_norm, mag_norm


class PhaseOnlyStrategy(ColorCombineStrategy):
    def __init__(self, saturation: float = 1.0, value: float = 1.0):
        self.saturation = saturation
        self.value = value

    def compute_sv(self, mag_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return (
            np.full_like(mag_norm, self.saturation),
            np.full_like(mag_norm, self.value),
        )


class MagnitudeGrayStrategy(ColorCombineStrategy):
    def compute_sv(self, mag_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        return np.zeros_like(mag_norm), mag_norm

    def to_rgb(self, mag_norm: np.ndarray) -> np.ndarray:
        return np.dstack([mag_norm, mag_norm, mag_norm])

    def magnitude_bar_rgb(self, mag_norm: np.ndarray) -> np.ndarray:
        return np.dstack([mag_norm, mag_norm, mag_norm]).reshape(len(mag_norm), 1, 3)