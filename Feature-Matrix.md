This summary table should give a high level overview of effects.  For detailed information please make/link to a subpage or appropriate reference.

To add a validation page to an effect you can make a new page using this template for your text. See the [Tree Ring Page](https://github.com/LSSTDESC/imSim/wiki/tree_ring_validation) for an example.

```
# Effect: 

Include Introductory text

## Contact person(s) if any:
## Reference Material:
## Data Provenance: 
## Model Details:
## Validation Criteria:
## Validation Results:
## Relevant Project Team for input if any: 
## Release and approval log:
```

and link it to the effect in the last column.

Go directly to: <br> 
[Sensor Effects](#sensor-effects) - [Sky Model](#sky-model) - [System Throughputs](#system-throughputs) - [Atmospheric PSF Model](#atmospeheric-model) - [Sky Model](#sky-model) - [Optical Model](#optical-model) - [Calibration Products](#calibration-products)

### Sensor Effects

| Effect | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------| ---------------| ----------------- | ----------- | ------------------ |
| Brighter Fatter  | GalSim Feature (link) | BF slopes measured on TS-X See LCA-XXX| GalSim reads in output from full electrostatic solver and does linear interpolation,  See page link| | 
| Tree Rings | tree_rings.py|  Data Taken at BNL on sensor XXX. 4 Sets of treerings can be found here.|    FFT of BNL data is used to synthesize a sum of sinusoids with amplitude XXX. | Page: [link](https://github.com/LSSTDESC/imSim/wiki/tree_ring_validation) <br> Two amplitude levels used to simulate hybrid focal plane. |
| CTE  |camera_readout.py| | | | |
| Noise Rate | camera_readout.py| | | | Noise rate is YYY|
| Xtalk | camera_readout.py | Currently Unknown | | xtalk values come from a PhoSim segmentation.txt. A notebook for parsing the file can be found [here](https://github.com/LSSTDESC/DC2_Repo/blob/master/Notebooks/PhoSim%20Instrumental%20Configuration.ipynb).  The values used by imSim are a local copy.|
| Hot Pixels/Rows  | See Note | | | We will mask locations without actually simulating them.|
| Fringing         | Not yet | | | Some formalism and a standalone simulation [here](https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=215845587). The hooks to implement code for this in exist now in the GalSim API (more info needed) |
| Cosmic Rays      | cosmic_rays.py <br> Approximately 10K cosmic rays which are randomly addd to the exposures can be be found in cosmic_ray_catalog.fits.gz|Template data taken from ITL test stands at UofA.| | We should normalize to mountain level. |
| Edge rolloff     | Not yet | | | |
| Bleeding         | Not yet | Test stand at Davis. Specialized bleed run. | |Current tests are exploring behavior at the midline for ITL and E2V sensors |

### Sky Model

| Effect   | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------- | ------------   | ----------------- | ----------- | ----------------------- |
| Sky Background| LSST eups package [git repo](https://github.com/lsst/sims_skybrightness) | Based on [ESO sky brightness model](http://www.eso.org/observing/etc/bin/gen/form?INS.MODE=swspectr+INS.NAME=SKYCALC) and all sky camera data from LSST site for twilight sky. | The model includes light from twilight (scattered sunlight), zodiacal light (scattered sunlight from SS dust), scattered moonlight, airglow, and emission lines from the upper and lower atmosphere. The model can return SEDs or magnitude per sq arcsec in LSST filters.  | Validation plots in the [SPIE paper](https://ui.adsabs.harvard.edu/#abs/2016SPIE.9910E..1AY/abstract). Note the model does not include any "weather" (e.g., clouds, variable OH emission). There is an option to change the solar activity, which scales the airglow component. |

### System Throughputs

| Effect   | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------- | ------------   | ----------------- | ----------- | ----------------------- |

### Atmospheric model

| Effect   | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------- | ------------   | ----------------- | ----------- | ----------------------- |

### Optical model

| Effect   | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------- | ------------   | ----------------- | ----------- | ----------------------- |
| Vignetting  | Not yet| | | |
| Ghosts  | Not currently possible| | | There is currently no optical ray trace|
| Abberated optics  | in PR |   Sensitivity matrix from LSST SE LCA-XXX                |    Difference from AO corrected mean represented as a sum of zernikes contributing a phase screen.               |  |

### Calibration Products

| Effect   | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------- | ------------   | ----------------- | ----------- | ----------------------- |