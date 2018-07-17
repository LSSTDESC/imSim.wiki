# Effect: Abberated Optics

The LSST active optics system (AOS) is designed to minimize optical aberrations by modifying the positions and surface figures of telescope components in real time. The LSST AOS is comprised of two separate systems. The **open** loop control system uses a lookup table to compensate for errors that are constant in time. These errors are mostly comprised of errors in the fabrication and construction of LSST. The **closed** loop control system uses wavefront sensors to detect slowly varying optical aberrations. This includes thermally and gravitationally induced shifts and low spatial order surface errors for each optical element. 

In the ideal case the AOS would be able to remove all optical aberrations introduced by the LSST optics system. However, in practice there are small, residual deviations that contribute to the PSF. Our goal is to simulate these residual errors and determine the induced optical aberrations. At present, we restrict ourselves to considering errors left uncorrected by the closed loop control system. This does not include errors introduced by noise the closed loop corrections.

## Contact person(s) if any:
Daniel Perrefort, Aaron Roodman, Josh Meyers, Bo Xin

## Reference Material
1. The abberated optics modeled by ImSim is based on the adaptive optics system as outlined in [Angeli, Xin et. al 2014](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/9150/1/Real-time-wavefront-control-system-for-the-Large-Synoptic-Survey/10.1117/12.2055390.short?SSO=1)
2.  A general overview on wavefront aberrations can be found in Aron Roodman's [DE School talk](http://www.lsst-desc.org/DEschool#roodman) from 2016.

## Data Provenance:

1. Zemax estimates for the nominal state of the LSST optics system were provided by Aaron Roodman
2. Values for the sensitivity matrix outlined in [Angeli, Xin et. al 2014](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/9150/1/Real-time-wavefront-control-system-for-the-Large-Synoptic-Survey/10.1117/12.2055390.short?SSO=1) were provided by Bo Xin.

## Model Details

Optical aberrations can be described by a superposition of Zernike Polynomials $Z_i$. These polynomials form a complete set of functions, each of which represents a unique optical aberration. For coordinates $x$, $y$ in the focal plane of LSST and $u$, $v$ in the exit pupil, we write this superposition as 
$$
W(u, v, x, y)=\Sigma_ia_i(u,v)Z_i(x,y)
$$
Note that the coefficients $a_i$ are position dependent. Given an arbitrary coordinate, we want to determine the corresponding set of Zernike coefficients. We can express these coefficients in terms of their nominal value $n_i$ and deviations from that nominal value $\delta n_i$. 
$$
W(u,v,x,y) = \Sigma_i (n_i(x,y) + \delta n_i(x,y)) Z_i(u,v)
$$
Since we are only considering slowly changing optical errors, in the present context $\delta n_i(u,v)$ represents the residual aberrations from the closed loop system. Estimates for the nominal Zernike coefficients have been calculated by Aaron Roodman using Zemax. This leaves us to determine the residual aberrations $\delta n$. 

The AOS consists of 50 degrees of freedom which are varied by the closed loop system. Using simulation results by Bo Xin, we create a set of 50 normal distributions that describe the uncorrected deviations for each degree of freedom. From these distributions we generate a random set of optical deviations that represent an independent state of the LSST optics system. 

In order to relate an optical state to the Zernike coefficients, we rely on a sensitivity matrix $A$. For a set of optical deviations $\bar d$, the corresponding deviations in the Zernike coefficients are given by 
$$
\delta \bar n = A \bar d
$$
The sensitivity matrix, and by extension δn, has been simulated for 35 positions in the LSST focal plane. The nominal Zernike coefficients at the same locations can be found by interpolating from the Zemax estimates. Summing these results together provides us with a spacial sampling of the full Zernike coefficient $a(u, v)$. 

In order to determine $a(u,v)$ at an arbitrary location, we perform a 2-D fit for each Zernike coefficient in position space. Since the Zernike polynomials are a complete set of functions in a circular aperture, we use a superposition of Zernike polynomials to perform this fit. Note that this superposition is not the same as the first Equation above.

## Validation Criteria

## Validation Results

## Relevant Project Team for input if any:

## Release and approval log: