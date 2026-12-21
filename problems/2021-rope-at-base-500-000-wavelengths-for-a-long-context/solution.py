
import numpy as np


def rope_inv_freq(d, base):
    """The d/2 inverse frequencies base ** (-2i/d)."""

    exponents = np.arange(0, d, 2) / d

    inv_freq = base ** (-exponents)

    return inv_freq.astype(float)


def wavelengths(d, base):
    """Positions per full turn for each pair: 2*pi / inv_freq."""

    inv_freq = rope_inv_freq(d, base)

    wavelength = (2 * np.pi) / inv_freq

    return wavelength


def full_turn_pairs(d, base, context):
    """How many pairs complete at least one full turn within context positions."""

    wavelength = wavelengths(d, base)

    count = np.sum(wavelength <= context)

    return int(count)


def max_wavelength(d, base):
    """Longest wavelength, rounded to 1 decimal."""

    wavelength = wavelengths(d, base)

    return float(round(np.max(wavelength), 1))
