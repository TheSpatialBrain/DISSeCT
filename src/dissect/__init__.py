"""DISSeCT: Decomposition of Inertial Sequences by Segmentation and Clustering in Tandem.

Companion code for Fayat et al., PLoS Biology (2025). The pipeline, as in the
example notebooks (notebooks/00 to 05):

1. Attitude estimation, with the AHRS filters of IMU-analysis
   (`imu_analysis.ahrs.ekf`, `gravity_in_sensor_frame`): attitude of the head
   from the IMU, then its gravitational and non-gravitational acceleration
   (notebook 00).
2. Segmentation (`dissect.changepoint_detection`): kernel change point
   detection (`kernelcpd_parallel`).
3. Features of each segment (`dissect.imu_feature_extraction`,
   `compute_feature_all`) and time-frequency features
   (`dissect.time_frequency`, `compute_feature_cwt`: the wavelet transform of
   the article).
4. Clustering of the segments: with scikit-learn, see notebook 03.

General functions for IMU data come from IMU-analysis (`imu_analysis`):
angles and heading (`angle_between`, `heading_vector`), sphere maps and 3D
plots of the attitude (`imu_analysis.sphere_plotting`, notebook 05). DISSeCT
keeps its plotting helpers (`dissect.plotting_helpers`, colors and reference
lines; `dissect.skeleton`, 3D pose) and the default column names
(`dissect.data_loading`).

The main functions are available directly, e.g. `dissect.compute_feature_all`.
Modules are only loaded when first used, so that `import dissect` stays fast.
"""

import importlib
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("dissect")
except PackageNotFoundError:  # not installed, e.g. imported from a source folder
    __version__ = "0.0.0"

_SUBMODULES = [
    "changepoint_detection",
    "data_loading",
    "imu_feature_extraction",
    "plotting_helpers",
    "skeleton",
    "time_frequency",
    "utils",
]

# Main functions, by module
_FUNCTIONS = {
    "changepoint_detection": ["kernelcpd_parallel", "approximate_gamma",
                              "chpt_to_label"],
    "imu_feature_extraction": ["compute_feature_all"],
    "time_frequency": ["compute_cwt", "get_linearly_spaced_cwt",
                       "compute_feature_cwt"],
}
_FUNCTION_MODULE = {f: m for m, fs in _FUNCTIONS.items() for f in fs}

__all__ = ["__version__", *_SUBMODULES, *_FUNCTION_MODULE]


def __getattr__(name):
    "Load submodules and main functions on first access."
    if name in _SUBMODULES:
        return importlib.import_module(f".{name}", __name__)
    if name in _FUNCTION_MODULE:
        module = importlib.import_module(f".{_FUNCTION_MODULE[name]}", __name__)
        return getattr(module, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__():
    return sorted(set(globals()) | set(__all__))
