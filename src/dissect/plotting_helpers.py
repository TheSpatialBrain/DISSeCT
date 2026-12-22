"""A few utils functions for plotting inertial data.

The general plots of 3D directions (sphere, xyz axes, color gradients, sphere
maps), formerly here, are in IMU-analysis: `imu_analysis.sphere_plotting`
(`plot_sphere_3d`, `plot_xyz_3d`, `plot_gradient`, `plot_sphere_map_gradient`).

Author: Romain FAYAT, February 2024"""
from cycler import cycler
from .utils import\
    grab_current_axis, iterate_if_first_arg_is_iterable, grab_ax_boundaries


RGB = ["#D55E00", "#009E73", "#0072B2"]
GREEN, PURPLE = "#74b652", "#7b52ae"
RGB_CYCLER = cycler(color=RGB)

@grab_current_axis
@iterate_if_first_arg_is_iterable
def plot_line_vertical(x, ax=None, **kwargs):
    """Plot a vertical line with abscisse x.

    Giving an iterable of values as input will result in the plot of multiple
    vertical lines at the given locations.
    """
    _, y_limits = grab_ax_boundaries(ax)
    ax.plot([x, x], y_limits, **kwargs)
    ax.set_ylim(y_limits)
    return ax


@grab_current_axis
@iterate_if_first_arg_is_iterable
def plot_line_horizontal(y, ax=None, **kwargs):
    """Plot an horizontal line with ordinate y.

    Giving an iterable of values as input will result in the plot of multiple
    horizontal lines at the given locations.
    """
    x_limits, _ = grab_ax_boundaries(ax)
    ax.plot(x_limits, [y, y], **kwargs)
    ax.set_xlim(x_limits)
    return ax
