# Changelog

Changes of DISSeCT-imu-python, the Python implementation of DISSeCT maintained by [TheSpatialBrain](https://github.com/TheSpatialBrain). Version 0.0.1 is the original code of [rfayat/DISSeCT](https://github.com/rfayat/DISSeCT), by Romain Fayat. Versions follow [semantic versioning](https://semver.org): before 1.0.0, a new minor version (0.x.0) may change results or functions.

## 0.1.0 (2026-12-22)

First release of the fork. Some results and functions differ from 0.0.1: see "Changes that affect results" and "Removed or moved".

### Changes that affect results

- **Time-frequency features**: `dissect.time_frequency` now implements the wavelet transform used for the article (WaveletComp's Morlet transform, after Torrence & Compo, 1998), in NumPy. `compute_feature_cwt()` reproduces the 42 time-frequency features of the article (to within 1e-13 on the example recording), with its column names (`gx-2.5-5.0`, ...) and order. Version 0.0.1 used ssqueezepy and gave different values. `compute_cwt()` takes `quantity` (`"power"` by default), and `get_linearly_spaced_cwt()` computes one scale at a time to save memory.
- **Zero crossings**: `number_crossing_m()` counts the passages through exactly `m` in both directions; it counted them upwards only. The gyroscope zero-crossing features change in 2 to 5% of the segments; the other kinematic features are unchanged.
- **Attitude estimate**: computed with the EKF of IMU-analysis (port of `ahrs` 0.4.0, with `frame="NED"`) instead of `ahrs` 0.3.0, whose measurement Jacobian is incorrect. The example data keeps the attitude of the article; notebook 00 shows how much it differs (5.9 degrees in median for the direction of gravity).
- **Segmentation**: `approximate_gamma()` draws its subsample with a seed (`random_state=0`), so the segmentation is the same at every run; it changed between runs (3784 to 3843 change points on the example recording).

### Removed or moved

- `dissect.angles`: removed. `get_angle()` is `imu_analysis.sphere.angle_between()`, `get_azimuth_estimate()` is `imu_analysis.sphere.heading_vector()` (quaternions in the order w, x, y, z), and `interpolate_saturated()` is `imu_analysis.interpolate_saturated()`. The AHRS helpers (`compute_quaternion_sensor2earth()`, `get_gravitational_acc()`) are replaced by `imu_analysis.ahrs.ekf()` and `gravity_in_sensor_frame()`.
- `dissect.plotting_helpers`: keeps the colors and reference lines; the sphere plots (`plot_sphere`, `plot_xyz`, `plot_gradient`, `cmap_from_range`, `plot_projected_euclidean_gradient`) are in `imu_analysis.sphere_plotting`.
- The `polar` extra (cartopy, angle_visualization) and the dependency on ssqueezepy are removed.

### Fixes

- `compute_feature_all()` passes each argument to the function that takes it (any argument other than `sr` raised a TypeError), and checks that the last change point is `len(imu)`.
- `compute_imu_features_basic()` computes the correlations on its `col_acc_R` and `col_gyr` arguments, not on the default columns.
- `compute_autoregressive_coef()`: the robust variant returned the transpose of the ordinary one.
- `split_and_map()` and `kernelcpd_parallel()` work with pandas 3.
- `skeleton`: `bodyparts_from_scheme()` keeps the order of the scheme; `translate_pose()` selects only the coordinate columns.
- Smaller fixes in `utils` and `plotting_helpers` (clear errors instead of NameErrors, no mutable default arguments).

### Installation and data

- Installation with [uv](https://docs.astral.sh/uv/) (`uv sync`) instead of conda, step by step for Windows, macOS and Linux. Python 3.11 to 3.14 (3.13 by default).
- The package is in `src/dissect`. `import dissect` gives access to the submodules and the main functions, and `dissect.__version__`.
- The example data is in `data/`, as Parquet files instead of pickles (readable from R too), described in `data/README.md`. The R implementation, [DISSeCT-imu-R](https://github.com/TheSpatialBrain/DISSeCT-imu-R), reads the same files.
- Notebook `00_preprocessing` is renamed `00_attitude_estimation`. The notebooks run with the current versions of the packages, and notebook 02 compares the features with the article's.
- The README explains the differences from the article.

## 0.0.1 (2024-09-21)

Original code of [rfayat/DISSeCT](https://github.com/rfayat/DISSeCT), by Romain Fayat, for Fayat et al., PLoS Biology, 2025.
