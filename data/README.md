# Example data

Data used by the example notebooks (`notebooks/`), from the article [Fayat et al., PLoS Biol 2025](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3003431). The full data set of the article is available on EBRAINS: [10.25493/8ATR-V87](https://search.kg.ebrains.eu/instances/07cc3f2e-a924-4054-afa2-c3ca85c6f195).

All files are tables in [Parquet](https://parquet.apache.org/) format, readable from Python (`pandas.read_parquet`, which needs `pyarrow`, installed by `uv sync`) and from R (e.g. `nanoparquet::read_parquet`; the R implementation, [DISSeCT-imu-R](https://github.com/TheSpatialBrain/DISSeCT-imu-R), downloads them from this repository). The pandas index of each table is stored with it: `counter` (IMU sample counter) or `window_id` (segment identifier); R reads it as an ordinary column.

## Example recording

One recording of 39 minutes (session `20211222_AM-RF011-00`).

| File | Content | Shape |
|---|---|---|
| `example_imu.parquet` | Head-mounted IMU, sampled at 300 Hz and processed as in `00_attitude_estimation.ipynb`: accelerometer (`ax`, `ay`, `az`, in g), gyroscope (`gx`, `gy`, `gz`, in °/s), attitude quaternions of the article (`qx`, `qy`, `qz`, `qw`), gravitational acceleration (`ax_G`, …) and non-gravitational acceleration (`ax_R`, …). The index (`counter`) is the IMU sample counter. | 700,418 × 16 |
| `example_chpt.parquet` | Segmentation of the article: start (`iloc_start`) and end (`iloc_end`, excluded) of each segment, as row positions in `example_imu.parquet`. See `01_changepoint.ipynb` for how it is computed and why the notebook does not reproduce it exactly. | 3,294 × 2 |
| `example_pose.parquet` | 3D pose estimate (anipose), one row per video frame: `x`, `y`, `z` coordinates of 12 body parts (`snout_x`, …), video chunk (`chunk`) and frame number in the chunk (`fnum`). The index is the IMU sample counter of each frame, as in `example_imu.parquet`. | 66,658 × 38 |

## Results of the article

For 32 recordings of 4 rats (44,322 segments). Each segment is identified by its `window_id`: recording, then start and end samples of the segment (`20211222_AM-RF011-00-0000000-0000198`).

| File | Content | Shape |
|---|---|---|
| `features.parquet` | Features of each segment, used by `03_clustering.ipynb`: 198 features as computed by `compute_feature_all` (`02_features.ipynb`), and 42 time-frequency features computed with an R implementation of the wavelet transform (named `gx-2.5-5.0`, …; `compute_feature_cwt` gives different values, see the main README). | 44,322 × 240 |
| `summary_table.parquet` | Clustering of the article: probability of each of the 48 clusters (`00` to `47`), outlier flag (`is_outlier`), cluster (`cluster`) and UMAP coordinates (`umap1`, `umap2`). | 44,322 × 52 |

## Your own data

Files that you add to this folder are ignored by Git (see `.gitignore`), so that recordings are not committed by mistake. Only the files above are part of the repository.
