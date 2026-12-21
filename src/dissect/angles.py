"""A few helper functions for processing angles.

The attitude itself is estimated with the AHRS filters of IMU-analysis
(`imu_analysis.ahrs`), see notebooks/00_attitude_estimation.ipynb.

Parts of the code are from the companion code for FAYAT et al. 2021:
    https://github.com/rfayat/sensors_IMU_head_tilt_rodents
"""
import numpy as np
from scipy.spatial.transform import Rotation as R


def get_angle(u, v, degrees=True):
    "Return the angle between two vectors or two sets of vectors."
    dot = np.multiply(u, v).sum(axis=-1)
    u_norm, v_norm = np.linalg.norm(u, axis=-1), np.linalg.norm(v, axis=-1)
    # Clip: rounding can push the normalized dot product slightly beyond +-1
    dot_normalized = np.clip(dot / (u_norm * v_norm), -1., 1.)
    # Compute the arc-cosine of the normalized dot product
    if degrees:
        return np.degrees(np.arccos(dot_normalized))
    else:
        return np.arccos(dot_normalized)






def get_rot_align_azimuth(u, v):
    """Return a rotation around the z axis aligning the azimuths of u and v.

    u is used as a reference here, i.e. the rotation needs to be applied to v.
    """
    # Compute both azimuths
    u_az = np.arctan2(u[1], u[0])
    v_az = np.arctan2(v[1], v[0])
    # Return the corresponding rotation around the z axis
    angle_rotation = u_az - v_az
    return R.from_euler("z", angle_rotation, degrees=False)


def get_azimuth_estimate(q_sensor2earth, first_sample_azimuth_zero=False):
    "Azimuth estimate from AHRS quaternions."
    r_sensor2earth = R.from_quat(q_sensor2earth)
    x_sensor = np.array([1., 0., 0.])
    azimuth = r_sensor2earth.apply(x_sensor)

    # Align the first sample with the x axis
    if first_sample_azimuth_zero:
        rot = get_rot_align_azimuth(np.array([1., 0., 0.]), azimuth[0])
        azimuth = rot.apply(azimuth)

    return azimuth
