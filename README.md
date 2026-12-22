# DISSeCT-imu-python

<img src="pictures/logo.png" alt="DISSeCT-imu-python logo" align="right" height="300">

Python implementation of DISSeCT ("Decomposition of Inertial Sequences by Segmentation and Clustering in Tandem").

> **Prefer R?** [DISSeCT-imu-R](https://github.com/TheSpatialBrain/DISSeCT-imu-R) implements the same pipeline as an R package, `dissect`, with the same example data and one walkthrough per notebook of this repository.

Companion code for [Fayat et al., PLoS Biol 2025](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3003431). If you use parts of this code in a scientific publication, please be kind enough to include a citation of the original paper.

The data set that goes with the article is publicly available on EBRAINS: [10.25493/8ATR-V87](https://search.kg.ebrains.eu/instances/07cc3f2e-a924-4054-afa2-c3ca85c6f195).

This repository is a fork of [rfayat/DISSeCT](https://github.com/rfayat/DISSeCT), written by Romain Fayat, and is maintained by [TheSpatialBrain](https://github.com/TheSpatialBrain).

## Installation

DISSeCT is installed with [uv](https://docs.astral.sh/uv/), which downloads the right version of Python (3.13) and all the packages into a folder `.venv` inside the project. It does not touch any other Python installation on your computer, and conda is not needed.

**Quick start** (if you already have Git and uv):

```bash
git clone --depth 1 https://github.com/TheSpatialBrain/DISSeCT-imu-python
cd DISSeCT-imu-python
uv sync
uv run jupyter lab
```

The step-by-step instructions below assume no prior experience. They take about 10 minutes, plus the downloads: DISSeCT with its example data (about 190 MB, 380 MB on disk) and the packages (about 900 MB on disk).

### 1. Open a terminal

All the commands below are typed in a terminal, one line at a time, pressing Enter after each.

- **Windows**: open the Start menu, type `PowerShell` and open **Windows PowerShell**.
- **macOS**: open **Terminal** (in Applications > Utilities, or search for it with Spotlight, ⌘ + Space).

### 2. Install Git

Git downloads DISSeCT, and uv uses it to download two of DISSeCT's dependencies from GitHub, so it is needed even if you download DISSeCT as a ZIP file. To check whether Git is already installed, type `git --version`: if it prints a version number, go to step 3.

- **Windows**: download and run the installer from [git-scm.com](https://git-scm.com/download/win), keeping the default options. Alternatively, type `winget install --id Git.Git -e`.
- **macOS**: type `git --version`. If Git is missing, macOS offers to install the *command line developer tools*, which include Git: click **Install** and wait for the end of the installation.

Then **close the terminal and open a new one**, so that it finds Git.

### 3. Install uv

- **Windows** (in PowerShell):
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
  Alternatively: `winget install --id=astral-sh.uv -e`.
- **macOS**:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
  Alternatively, with [Homebrew](https://brew.sh): `brew install uv`.

Then **close the terminal and open a new one**, and check that `uv --version` prints a version number. See uv's [installation page](https://docs.astral.sh/uv/getting-started/installation/) for other options.

### 4. Download DISSeCT

Go to the folder where you want to put DISSeCT (here, your Documents folder), then download it:

```bash
cd ~/Documents
git clone --depth 1 https://github.com/TheSpatialBrain/DISSeCT-imu-python
cd DISSeCT-imu-python
```

This creates a folder `DISSeCT-imu-python` with the code, the example notebooks and the example data (described in [`data/README.md`](data/README.md)). The last line moves into it: run all the following commands from this folder.

`--depth 1` downloads only the current version of the files, not the whole history of the repository (which also holds earlier versions of the example data): this halves the download. `git pull` works as usual afterwards.

### 5. Install Python and the dependencies

```bash
uv sync
```

The first time, uv downloads Python 3.13 if needed and all the packages, which takes a few minutes; it then prints the list of installed packages. The packages and their versions are recorded in `uv.lock`, so everyone gets the same versions, on Windows, macOS and Linux. Running `uv sync` again later only installs what changed.

### 6. Open the example notebooks

The notebooks are in the folder `notebooks`, numbered in the order of the pipeline (`00_attitude_estimation` to `05_polar_plot`). Either:

- **With JupyterLab**, from the `DISSeCT-imu-python` folder:
  ```bash
  uv run jupyter lab
  ```
  JupyterLab opens in your web browser. Open the folder `notebooks`, then a notebook. To stop JupyterLab, go back to the terminal and press Ctrl + C.
- **With [Positron](https://positron.posit.co) or [VS Code](https://code.visualstudio.com)** (with its Python and Jupyter extensions): open the `DISSeCT-imu-python` folder (File > Open Folder), open a notebook, and choose the Python interpreter of the project, in `DISSeCT-imu-python/.venv`, as the notebook's kernel (*Select Kernel* or the interpreter menu, top right).

### Updating DISSeCT

From the `DISSeCT-imu-python` folder:

```bash
git pull
uv sync
```

### Versions

Each release has a version number and a tag (`v0.1.0`, ...); [`CHANGELOG.md`](CHANGELOG.md) lists what changed. To reproduce an analysis with a given version, download that version instead of the latest code:

```bash
git clone --depth 1 --branch v0.1.0 https://github.com/TheSpatialBrain/DISSeCT-imu-python
```

In an existing folder, `git fetch --tags` then `git checkout v0.1.0` (and `uv sync`) switch to it; `git checkout main` comes back to the latest code. In Python, `dissect.__version__` gives the installed version.

### Troubleshooting

- **`git` or `uv` is "not recognized" or "command not found"**: close the terminal and open a new one after installing them. On Windows, if it persists, restart the computer.
- **The notebook cannot import `dissect`, or its kernel is not the project's**: the notebook runs with another Python. Select the interpreter in `DISSeCT-imu-python/.venv` (step 6), or start JupyterLab with `uv run jupyter lab` from the `DISSeCT-imu-python` folder.
- **`uv sync` tries to compile a package ("Building ...") and fails**: this happens on computers for which some packages are not provided pre-built. In particular, Macs with an Intel processor are not supported: the attitude filter uses Numba, which no longer provides packages for them, and compiling it is out of reach. Use a Mac with Apple silicon (M1 or later), a Windows PC or Linux.
- **Memory**: the example notebooks need about 2 GB of free memory (notebook `02_features`, for the whole example recording).

### Attitude estimate

The attitude (tilt) of the head is estimated with the Extended Kalman Filter of the [ahrs](https://github.com/Mayitzin/ahrs) package (version 0.4.0), as ported to [Numba](https://numba.pydata.org/) in [TheSpatialBrain/IMU-analysis](https://github.com/TheSpatialBrain/IMU-analysis), which `uv sync` installs automatically. It replaces [rfayat/AHRS_cython](https://github.com/rfayat/AHRS_cython), which needed a compiler and relied on `ahrs` 0.3.0, whose EKF has an incorrect measurement Jacobian: the attitude estimates therefore differ slightly from those of the original paper (median difference of about 4 degrees on the example recording), and match the accelerometer of a still head slightly better.

DISSeCT calls the functions of IMU-analysis directly (`imu_analysis.ahrs.ekf()` and `gravity_in_sensor_frame()`), with the parameters of [Fayat et al., 2021](https://doi.org/10.3390/s21186318) (`var_acc = 2e-3`, `var_gyr = 0.75`, `frame = "NED"`): see `notebooks/00_attitude_estimation.ipynb`. IMU-analysis also provides the steps that come before, for new recordings: offsets, alignment of the axes to the head reference frame (see its [notebook 4](https://github.com/TheSpatialBrain/IMU-analysis/blob/main/analysis/python/notebooks/4_running_ahrs_filters.ipynb)), and interpolation of saturated samples (`imu_analysis.interpolate_saturated()`, e.g. for a gyroscope that reached the limit of its range).

IMU-analysis is also where DISSeCT's general functions for 3D directions now live: the angles and the heading used by the features (`angle_between()`, `heading_vector()`), and the sphere maps and 3D plots of notebook `05_polar_plot` (`imu_analysis.sphere_plotting`, adapted from [rfayat/angle_visualization](https://github.com/rfayat/angle_visualization), which is no longer needed, nor is cartopy). DISSeCT keeps the functions specific to behavioural mapping: segmentation, features, time-frequency analysis, clustering and the skeleton plots.

## Differences from the article

The example notebooks run with current versions of the packages, which changes some results slightly compared with Fayat et al. (2025):

- **Attitude estimate**: computed with the EKF of `ahrs` 0.4.0 instead of 0.3.0 (see above). The example data (`data/example_imu.parquet`) keeps the attitude estimates of the article, which the next notebooks use: `00_attitude_estimation.ipynb` shows how much they differ (the direction of gravity differs by 5.9 degrees in median over its first five minutes).
- **Segmentation**: `data/example_chpt.parquet` holds the segmentation of the article, used by `02_features.ipynb`. `01_changepoint.ipynb` estimates the bandwidth of the rbf kernel on the example recording (with a fixed random seed), whereas the article used a value computed on another recording, so it finds different change points.
- **Features**: with the article's segmentation, `02_features.ipynb` reproduces the features of the article for the example recording, except the gyroscope zero crossings (`gx/gy/gz_zerocrossing`), which now count crossings through exactly 0 in both directions (a few percent of the segments differ). The time-frequency features are the same as the article's: the article computed them with the R package WaveletComp, and `dissect.time_frequency` implements the same wavelet transform.
- **Clustering**: `03_clustering.ipynb` clusters the features of the article (`data/features.parquet`). With recent versions of scikit-learn, the Gaussian mixture gives different clusters than in the article for the same random seed (the stored outputs of the article are in `data/summary_table.parquet`); different seeds already give clusterings that differ as much.
