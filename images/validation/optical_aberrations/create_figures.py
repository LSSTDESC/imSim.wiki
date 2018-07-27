"""
Code for verification plots of the optical aberrations model.
"""

import os

from astropy.io import fits
from matplotlib import pyplot as plt
plt.switch_backend('agg')
import numpy as np

from desc.imsim.optical_system import OpticalZernikes
from desc.imsim.optical_system import mock_deviations

NOMINAL_PATH = os.path.abspath('../../../data/optics_data/annular_zemax_estimates.fits')


def calc_residuals(func, coefficients):
    """Calculates the residuals for a fit of the zernike coefficients

    @param [in] func is the fit function to calculate residuals for

    @param [in] coefficients is a (19, 35) array of the expected coefficients

    @param [out] a (19, 35) array of residuals in the zernike coefficients for
    z=1 through z=22
    """

    num_positions = coefficients.shape[0]
    num_coefficients = coefficients.shape[1]

    x_cart, y_cart = OpticalZernikes().cartesian_coords
    residuals = np.zeros((num_positions, num_coefficients))
    for i, (x_i, y_i) in enumerate(zip(x_cart, y_cart)):
        fit_coefficients = func(x_i, y_i)
        residuals[:, i] = np.subtract(coefficients[:, i], fit_coefficients)

    return residuals


def scatter_plot_array(x, y, z, title, path, frmt, borders=True, s=None):
    """Write to file a plot of data from a (35, 19) array

    @param [in] x is the horizontal plotting coordinate

    @param [in] y is the vertical plotting coordinate

    @param [in] z is the color map value

    @param [in] title is the title of the output figure

    @param [in] path is the desired output location of the image

    @param [in] frmt is the desired format of the image (eg. pdf or png)

    @param [in] borders specifies whether to draw borders around each scatter point

    @param [in] s is the size of each point
    """

    ticks = np.arange(-2, 2.5, .5)
    tick_labels = ['-2', '', '-1', '', '0', '', '1', '', '2']
    fig = plt.figure(figsize=(9, 8))
    plt.subplots_adjust(wspace=.4)
    for i in range(9):
        axis = fig.add_subplot(3, 3, i + 1)
        axis.set_ylim(-2, 2)
        axis.set_xlim(-2, 2)
        for sub_axis in (axis.yaxis, axis.xaxis):
            sub_axis.set_ticks(ticks)
            sub_axis.set_ticklabels(tick_labels)

        if i % 3:
            axis.set_yticklabels([])

        else:
            axis.set_ylabel(r'Focal  Plane  $\phi$  (Deg)',
                            fontsize=11, labelpad=10)

        if i < 6:
            axis.set_xticklabels([])

        else:
            axis.set_xlabel(r'Focal  Plane  $\theta$  (Deg)',
                            fontsize=11, labelpad=10)

        vlim = max(np.abs(np.amin(z)), np.abs(np.amax(z)))
        scatter = axis.scatter(x, y,
                               c=z[i],
                               cmap='bwr',
                               label=r'{}$^{{th}}$ order'.format(i + 4),
                               vmin=-vlim,
                               vmax=vlim,
                               s=s)

        if borders:
            axis.scatter(x, y, facecolors='none', edgecolors='black', alpha=.3)

        fig.suptitle(title, y=0.94, fontsize=20)
        axis.legend()
        cb = fig.colorbar(scatter)
        cb.ax.set_yticklabels(cb.ax.get_yticklabels())

    plt.savefig(path, format=frmt)


def plot_nominal_zernikes(data_path, outpath, frmt):
    """Write to file a plot of the nominal Zernike polynomials

    @param [in] path is the desired output location of the image

    @param [in] frmt is the desired format of the image (eg. jpeg or eps)
    """

    # plot nominal Zernike maps
    zernike_data = fits.open(NOMINAL_PATH)[0].data

    fig, axes = plt.subplots(3, 3, figsize=(8, 8))
    flat_ax = axes.flatten()
    for i in range(9):
        im = flat_ax[i].imshow(zernike_data[:, :, i],
                               aspect='auto',
                               origin='lower',
                               extent=(-2., 2., -2., 2.))

        cb = fig.colorbar(im, ax=flat_ax[i])
        cb.ax.set_yticklabels(cb.ax.get_yticklabels())

        flat_ax[i].set_title('Zernike {}'.format(i + 1))

        ticks = np.arange(-2, 2.5, .5)
        tick_labels = ['-2', '', '-1', '', '0', '', '1', '', '2']
        for sub_axis in (flat_ax[i].yaxis, flat_ax[i].xaxis):
            sub_axis.set_ticks(ticks)
            sub_axis.set_ticklabels(tick_labels)

    plt.tight_layout()
    plt.savefig(path, format=frmt)


def plot_mock_deviations(num_runs, path, frmt):
    """Plots a sampling of the distributions for each degree of freedom

    @param [in] num_runs is the number of mock optical deviations to generate

    @param [in] path is the desired output location of the image

    @param [in] format is the desired format of the image (eg. pdf or png)
    """

    deviations = mock_deviations()
    num_dof = len(deviations)
    assert len(deviations) > 0

    hist_data = np.zeros((num_dof, num_runs))
    for i in range(num_runs):
        hist_data[:, i] = mock_deviations()

    fig, axes = plt.subplots(4, 3, figsize=(8.5, 12))
    label = 'DOF {}: std={:03.2f}'
    flat_ax = axes.flatten()
    for i in range(12):
        std = np.std(hist_data[i])
        flat_ax[i].hist(hist_data[i], label=label.format(i + 1, std))
        bound = max(min(hist_data[i]), max(hist_data[i]))
        flat_ax[i].set_xlim(-abs(bound), abs(bound))
        flat_ax[i].set_ylim(0, 300)
        flat_ax[i].legend()

    plt.subplots_adjust(wspace=.4)
    plt.subplots_adjust(hspace=.4)
    fig.suptitle("Random Optical Perturbations LSST".format(num_runs),
                 y=0.94, fontsize=20)

    plt.savefig(path, format=frmt)


if __name__ == "__main__":

    fig_dir = './figs/'
    if not os.path.exists(fig_dir):
        os.mkdir(fig_dir)

    clz = OpticalZernikes()
    x, y = [], []
    for xi in np.arange(-2, 2, .05):
        for yi in np.arange(-2, 2, .05):
            if xi ** 2 + yi ** 2 <= 1.75 ** 2:
                x.append(xi)
                y.append(yi)

    optical_system = OpticalZernikes()
    z = optical_system.cartesian_coeff(x, y)

    print('Plotting optical deviations...')
    deviations_path = os.path.join(fig_dir, 'deviations.png')
    plot_mock_deviations(1000, deviations_path, 'png')

    print('Plotting zernike fits...')
    scatter_plot_array(x, y, z,
                       title='Residual Aberrations in the LSST AOS',
                       path=os.path.join(fig_dir, 'zern_fit.png'),
                       frmt='png',
                       borders=False,
                       s=2)

    print('Plotting total coefficients...')
    scatter_plot_array(*clz.cartesian_coords,
                       z=clz.sampling_coeff,
                       title='Total Zernike Coefficients (Nominal + Deviations)',
                       path=os.path.join(fig_dir, 'total_coeff.png'),
                       frmt='png')

    print('Plotting coefficient deviations...')
    scatter_plot_array(*clz.cartesian_coords,
                       z=clz.deviation_coeff,
                       title='Deviations in Nominal Coefficients',
                       path=os.path.join(fig_dir, 'zern_deviations.png'),
                       frmt='png')

    print('Plotting nominal coefficients...')
    scatter_plot_array(*clz.cartesian_coords,
                       z=clz.nominal_coeff,
                       title='Nominal Zernike Coefficients',
                       path=os.path.join(fig_dir, 'nominal_coeff.png'),
                       frmt='png')

    print('Plotting fit residuals...')
    fit_residuals = calc_residuals(clz.cartesian_coeff, clz.sampling_coeff)
    scatter_plot_array(*clz.cartesian_coords,
                       z=fit_residuals,
                       title='Fit Residuals',
                       path=os.path.join(fig_dir, 'fit_resids.png'),
                       frmt='png')
