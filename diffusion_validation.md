# Effect: Diffusion

During the propagation of electrons inside the silicon, they are repeatedly scattered that leads to their displacement in the pixel plane.

## Contact person(s) if any:
Craig Lage, Andrei Nomerotski/SAWG

## Reference Material:
Description of theoretical model used to estimate electron diffusion amplitude is given in Craig Lage' [document](https://github.com/karpov-sv/Poisson_CCD22/raw/hole20/docs/BF_WP_11Nov16.pdf) on Poisson\_CCD22 low-level simulator.
Discussion of whether this model properly describes the diffusion of Fe66 hits seen in the experiments is presented in the following talks by Sergey Karpov - [1](https://confluence.slac.stanford.edu/download/attachments/229017346/Karpov_Diffusion_in_Poisson_Simulator.pdf?version=1&modificationDate=1527604748000&api=v2), [2](https://confluence.slac.stanford.edu/download/attachments/229017346/Karpov_Diffusion_in_Poisson_Simulator_cont.pdf?version=3&modificationDate=1530023967000&api=v2).

## Data Provenance:

Data for validation are taken from the following sensors tested at BNL under different bias voltages:

- ITL-3800C-092
- ITL-3800C-095
- ITL-3800C-307
- E2V-CCD250-107

## Model Details:

The amount of diffusion to apply is defined in [GalSim:galsim/sensor.py](https://github.com/GalSim-developers/GalSim/blob/master/galsim/sensor.py), inside **_calculate_diff_step** function, as

```python
# 0.026 is kT/q at room temp (298 K)
diff_step = np.sqrt(2 * 0.026 * CCDTemperature / 298.0 / Vdiff) * SensorThickness
```

It implements the diffusion model explained in detail in Appendix E of [this document](https://github.com/craiglagegit/Poisson_CCD22/raw/hole20/docs/BF_WP_11Nov16.pdf).

This model is [known](https://confluence.slac.stanford.edu/download/attachments/229017346/Karpov_Diffusion_in_Poisson_Simulator.pdf?version=1&modificationDate=1527604748000&api=v2) to underestimate the diffusion by ~2 times in respect to experimental data on Fe55 hits, so the use of an effective electron mass correction from [Green (1989)](https://doi.org/10.1063/1.345414) has been proposed by Craig Lage. However, as of Jul 20, 2018, this correction is still not incorporated into GalSim.


## Validation Criteria:

The amount of diffusion under different experimental setups is measured by fitting the Fe55 hit marks in acquired images with Gaussian model using [NGMIX](https://github.com/esheldon/ngmix) code by Erin Sheldon. The validity of fitting procedure for significantly undersampled case of Fe55 hits has been specifically studied by generating and pixelizing the clouds of electrons with different sizes and sub-pixel center positions, fitting them in the same way as Fe55 hits, and then comparing the results with original sizes. The procedure has been found to be unbiased in the parameter region of interest for Fe55 fitting, and therefore applicable for the validation.

[[/images/validation/diffusion/diffusion_ngmix.png|Validation of NGMIX Gaussian fitter]]

The following distributions have been obtained for the sizes of Fe55 hits under different bias voltages on different CCDs:

[[/images/validation/diffusion/diffusion_fe55_voltages.png|Sizes of Fe55 hits under different voltages]]

## Validation Results:

Current (as of Jul 20, 2018) GalSim version uses the value of diffusion inconsistent with the Fe55 results shown above.

[[/images/validation/diffusion/diffusion_galsim.png|Comparison of the GalSim diffusion amplitude with the sizes of Fe55 hits for different bias voltages]]

## Relevant Project Team for input if any:
Camera

## Release and approval log:
07/20/18 - Initial Version - Sergey Karpov
