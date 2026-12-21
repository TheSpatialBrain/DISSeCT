# DISSeCT
[![DOI](https://zenodo.org/badge/690040136.svg)](https://zenodo.org/badge/latestdoi/690040136)

Decomposition of Inertial Sequences by Segmentation and Clustering in Tandem.

Companion code for [Fayat et al., PLoS Biol 2025](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3003431). If you use parts of this code in a scientific publication, please be kind enough to include a citation of the original paper.

The data set that goes with the article is publicly available on EBRAINS: [10.25493/8ATR-V87](https://search.kg.ebrains.eu/instances/07cc3f2e-a924-4054-afa2-c3ca85c6f195).

This repository is a fork of [rfayat/DISSeCT](https://github.com/rfayat/DISSeCT), written by Romain Fayat, and is maintained by [TheSpatialBrain](https://github.com/TheSpatialBrain).

## Installation

The project is managed with [uv](https://docs.astral.sh/uv/), which installs Python and all dependencies in a virtual environment inside the project folder (`.venv`). Conda is not needed. If uv is not installed yet, follow its [installation instructions](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/TheSpatialBrain/DISSeCT
cd DISSeCT
uv sync --extra polar
```

`uv sync` reads `pyproject.toml`, installs Python 3.14 if needed, and creates `.venv` with the exact package versions recorded in `uv.lock` (identical on Linux, macOS and Windows). The `polar` extra adds the requirements of the polar plots (notebook `05_polar_plot`): [cartopy](https://scitools.org.uk/cartopy/) and [rfayat/angle_visualization](https://github.com/rfayat/angle_visualization). Omit `--extra polar` if you do not need them. Recent versions of cartopy are installed from wheels and do not need a separate installation of GEOS or PROJ.

To run the example notebooks, either:

- start Jupyter from the project: `uv run jupyter lab`;
- or open the notebooks in VS Code or Positron and select the interpreter of the project's `.venv`.

### Attitude estimate

The attitude (tilt) of the head is estimated with the Extended Kalman Filter of the [ahrs](https://github.com/Mayitzin/ahrs) package (version 0.4.0), as ported to [Numba](https://numba.pydata.org/) in [TheSpatialBrain/IMU-analysis](https://github.com/TheSpatialBrain/IMU-analysis), which `uv sync` installs automatically. It replaces [rfayat/AHRS_cython](https://github.com/rfayat/AHRS_cython), which needed a compiler and relied on `ahrs` 0.3.0, whose EKF has an incorrect measurement Jacobian: the attitude estimates therefore differ slightly from those of the original paper (median difference of about 4 degrees on the example recording), and match the accelerometer of a still head slightly better.

## Differences from the article

The example notebooks run with current versions of the packages, which changes some results slightly compared with Fayat et al. (2025):

- **Attitude estimate**: computed with the EKF of `ahrs` 0.4.0 instead of 0.3.0 (see above). The example data (`data_example/example_imu.pickle`) keeps the attitude estimates of the article.
- **Segmentation**: `data_example/example_chpt.pickle` holds the segmentation of the article, used by `02_features.ipynb`. `01_changepoint.ipynb` estimates the bandwidth of the rbf kernel on the example recording (with a fixed random seed), whereas the article used a value computed on another recording, so it finds different change points.
- **Features**: with the article's segmentation, `02_features.ipynb` reproduces the features of the article for the example recording, except the gyroscope zero crossings (`gx/gy/gz_zerocrossing`), which now count crossings through exactly 0 in both directions (a few percent of the segments differ), and the time-frequency features. These are computed with [ssqueezepy](https://github.com/OverLordGoldDragon/ssqueezepy) instead of an R implementation: on the example recording, they correlate with those of the article (r = 0.86 to 0.90 per feature) but on a different scale (about 1.2 lower in log10 units), and their names differ (`gx_2.5-5.0` here, `gx-2.5-5.0` in `features.pickle`).
- **Clustering**: `03_clustering.ipynb` clusters the features of the article (`data_example/features.pickle`). With recent versions of scikit-learn, the Gaussian mixture gives different clusters than in the article for the same random seed (the stored outputs of the article are in `data_example/summary_table.pickle`); different seeds already give clusterings that differ as much.
