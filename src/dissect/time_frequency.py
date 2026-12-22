"""Time-frequency features, from a continuous wavelet transform.

The article (Fayat et al., 2025) computed these features with the R package
WaveletComp. This module reproduces them: a Morlet continuous wavelet
transform computed with the FFT, after Torrence & Compo (1998), with the
conventions of WaveletComp (standardized signal padded with zeros, period of a
scale s equal to 2 pi s / omega0, power |W|^2 / s, after Liu et al., 2007).
The R implementation, DISSeCT-imu-R, uses the same transform.

References
----------
Torrence, C., & Compo, G. P. (1998). A practical guide to wavelet analysis.
Bulletin of the American Meteorological Society, 79(1), 61-78.

Liu, Y., Liang, X. S., & Weisberg, R. H. (2007). Rectification of the bias in
the wavelet power spectrum. Journal of Atmospheric and Oceanic Technology,
24(12), 2093-2102.

Author: Romain FAYAT, January 2024; transform of the article: Guillaume Dugué, 2026
"""
from itertools import pairwise

import numpy as np
import pandas as pd

from dissect.data_loading import COL_ACC_R, COL_GYR, SR
from dissect.utils import split_and_map

OMEGA0 = 6.  # central angular frequency of the Morlet wavelet


def cwt_scales(fmin=2.5, fmax=20., dj=1 / 20):
    """Scales of the transform between the frequencies fmin and fmax.

    As WaveletComp: the smallest scale has the period 1 / fmax, then the
    scales are spaced by `dj` octaves, up to the period 1 / fmin.

    Returns
    -------
    scales, frequencies: arrays, shape=(n_scales,)
        The scales (increasing) and their frequencies in Hz (decreasing).
    """
    ff = 2 * np.pi / OMEGA0  # period / scale
    lower_period, upper_period = 1 / fmax, 1 / fmin
    J = int(np.log2(upper_period / lower_period) / dj)
    scales = lower_period / ff * 2 ** (np.arange(J + 1) * dj)
    return scales, 1 / (ff * scales)


def _cwt_scale_by_scale(x, sr=SR, fmin=2.5, fmax=20., dj=1 / 20):
    """Yield (frequency, scale, W) for each scale, from the highest frequency."""
    x = np.asarray(x, dtype=float)
    if np.isnan(x).any():
        raise ValueError("x has missing values.")
    n = len(x)
    dt = 1 / sr
    scales, frequencies = cwt_scales(fmin, fmax, dj)

    # Standardize (with the n - 1 standard deviation, as R) and pad with
    # zeros to twice the nearest power of 2
    N = int(2 ** (np.trunc(np.log2(n) + 0.5) + 1))
    x = (x - x.mean()) / x.std(ddof=1)
    fx = np.fft.fft(np.concatenate([x, np.zeros(N - n)]))

    # Angular frequencies of the FFT
    k = np.arange(1, N // 2 + 1) * 2 * np.pi / (N * dt)
    omega = np.concatenate([[0.], k, -k[: (N - 1) // 2][::-1]])
    positive = omega > 0

    for f, s in zip(frequencies, scales):
        # Normalized Morlet wavelet in Fourier space (Torrence & Compo, eq. 6)
        daughter = np.zeros(N)
        daughter[positive] = (np.pi ** -0.25 * np.sqrt(2 * np.pi * s / dt)
                              * np.exp(-(s * omega[positive] - OMEGA0) ** 2 / 2))
        yield f, s, np.fft.ifft(fx * daughter)[:n]


def _quantity(W, s, quantity):
    if quantity == "power":
        return (W.real ** 2 + W.imag ** 2) / s
    if quantity == "amplitude":
        return np.abs(W) / np.sqrt(s)
    if quantity == "modulus":
        return np.abs(W)
    if quantity == "complex":
        return W
    raise ValueError("quantity must be 'power', 'amplitude', 'modulus' or 'complex'.")


def compute_cwt(x, sr=SR, fmin=2.5, fmax=20., dj=1 / 20, quantity="power"):
    """Continuous wavelet transform (Morlet wavelet) of a 1D signal.

    Same as WaveletComp's `analyze.wavelet(x, dt=1/sr, dj=dj,
    lowerPeriod=1/fmax, upperPeriod=1/fmin, loess.span=0)` and as
    `compute_cwt()` in DISSeCT-imu-R.

    Inputs
    ------
    x: array, shape=(n_samples,)
        The input signal, without missing values.

    sr: float (default: 300.)
        The sampling rate of the signal, in Hz.

    fmin, fmax: floats (default: 2.5, 20.)
        The lowest and highest frequencies, in Hz.

    dj: float (default: 1/20)
        Spacing of the scales, in octaves (20 voices per octave).

    quantity: str (default: 'power')
        'power' (|W|^2 / s), 'amplitude' (|W| / sqrt(s)), 'modulus' (|W|)
        or 'complex' (W).

    Returns
    -------
    W: array, shape=(n_samples, n_scales)
        The transform, columns in increasing frequency.

    f: array, shape=(n_scales,)
        The frequencies (Hz) of the columns of W, increasing.
    """
    columns, frequencies = [], []
    for f, s, W in _cwt_scale_by_scale(x, sr, fmin, fmax, dj):
        columns.append(_quantity(W, s, quantity))
        frequencies.append(f)
    return np.stack(columns[::-1], axis=1), np.array(frequencies[::-1])


def get_linearly_spaced_cwt(x, fmin=2.5, fmax=20, nbins=7, sr=SR, dj=1 / 20, quantity="power"):
    """Average wavelet power of x in linearly spaced frequency bands.

    The power is averaged over the scales whose frequency is in each band
    [f_low, f_high[. Computed scale by scale, so that the whole transform
    is never in memory.

    Inputs
    ------
    x: Series or 1-dimensional array, shape=(n_samples,)
        The input signal.

    fmin, fmax: floats (default: 2.5, 20.)
        The minimal and maximal frequency boundaries in Hertz.

    nbins: int (default: 7)
        Number of frequency bands.

    sr, dj, quantity: see `compute_cwt`.

    Returns
    -------
    out, DataFrame, shape=(n_samples, nbins)
        The averaged quantity for each band, with columns named
        `<name>-<f_low>-<f_high>` (e.g. `gx-2.5-5.0`, as in the article) for
        a named Series, `<f_low>-<f_high>` otherwise.
    """
    if isinstance(x, pd.Series):
        index = x.index.copy()
        prepend = f"{x.name}-" if x.name is not None else ""
        x = x.values
    elif isinstance(x, np.ndarray) and x.ndim == 1:
        index = None
        prepend = ""
    else:
        raise ValueError("Input must be pd.Series or 1d array.")

    bins = np.linspace(fmin, fmax, nbins + 1)
    sums = np.zeros((len(x), nbins))
    counts = np.zeros(nbins)
    for f, s, W in _cwt_scale_by_scale(x, sr, fmin, fmax, dj):
        band = np.searchsorted(bins, f, side="right") - 1
        if 0 <= band < nbins:
            sums[:, band] += _quantity(W, s, quantity)
            counts[band] += 1
    with np.errstate(invalid="ignore"):
        means = sums / counts
    columns = [f"{prepend}{lo:.1f}-{hi:.1f}" for lo, hi in pairwise(bins)]
    return pd.DataFrame(means, columns=columns, index=index)


def compute_feature_cwt(imu, chpt, sr=SR, col_gyr=COL_GYR, col_acc_R=COL_ACC_R,
                        fmin=2.5, fmax=20., nbins=7):
    """Time-frequency features of each segment, as in the article.

    For each channel (angular velocity, then residual acceleration), the
    wavelet power of the whole recording averaged in `nbins` bands
    (`get_linearly_spaced_cwt`), its median over each segment, then its
    log10. With the default arguments and the article's segmentation, this
    gives the 42 time-frequency features of the article (columns
    `gx-2.5-5.0` to `az_R-17.5-20.0` of `data/features.parquet`).

    `chpt` contains the end index (exclusive) of each segment, the last one
    being `len(imu)`.
    """
    out = []
    for c in col_gyr + col_acc_R:
        banded = get_linearly_spaced_cwt(imu[c], fmin=fmin, fmax=fmax, nbins=nbins, sr=sr)
        medians = split_and_map(banded, chpt[:-1], lambda x: np.median(x, axis=0))
        out.append(pd.DataFrame(np.vstack(medians), columns=banded.columns))
    return np.log10(pd.concat(out, axis=1))
