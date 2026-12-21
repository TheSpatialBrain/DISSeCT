# DISSeCT
[![DOI](https://zenodo.org/badge/690040136.svg)](https://zenodo.org/badge/latestdoi/690040136)

Decomposition of Inertial Sequences by Segmentation and Clustering in Tandem.

Companion code for [Fayat et al. 2024. (preprint)](https://www.biorxiv.org/content/10.1101/2024.09.20.613901v1), doi:[10.1101/2024.09.20.613901](https://doi.org/10.1101/2024.09.20.613901). If you use parts of this code in a scientific publication, please be kind enough to include a citation of the original paper.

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

Notebook `02_features` computes a continuous wavelet transform of the whole recording, which needs about 6 GB of memory for the example data.

### Attitude estimate

The attitude (tilt) of the head is estimated with the Extended Kalman Filter of the [ahrs](https://github.com/Mayitzin/ahrs) package (version 0.4.0), as ported to [Numba](https://numba.pydata.org/) in [TheSpatialBrain/IMU-analysis](https://github.com/TheSpatialBrain/IMU-analysis), which `uv sync` installs automatically. It replaces [rfayat/AHRS_cython](https://github.com/rfayat/AHRS_cython), which needed a compiler and relied on `ahrs` 0.3.0, whose EKF has an incorrect measurement Jacobian: the attitude estimates therefore differ slightly from those of the original paper (median difference of about 4 degrees on the example recording), and match the accelerometer of a still head slightly better.
