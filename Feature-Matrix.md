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
| Brighter Fatter  | GalSim Feature (link) | BF slopes measured on TS-X See LCA-XXX| GalSim reads in output from full electrostatic solver and does linear interpolation,  See page link| Page: [link](https://github.com/LSSTDESC/imSim/wiki/brighter_fatter_validation) <br> The solution to a full electrostatic solver interpolates distorted pixel boundaries as function of pixel level. These boundaries are used as the sensor is being filled with electrons. |
| Diffusion | GalSim Feature (link) | Diffusion Parameters measured with Fe55| GalSim reads in output from full electrostatic solver and does linear interpolation,  See page link| Page: [link](https://github.com/LSSTDESC/imSim/wiki/diffusion_validation) <br> The electrostatic solver used for the brighter-fatter effect models both diffusion and the brighter fatter effect simultaneously.|
| Tree Rings | tree_rings.py|  Data Taken at BNL on sensor XXX. 4 Sets of tree-rings can be found here.|    FFT of BNL data is used to synthesize a sum of sinusoids with amplitude XXX. | Page: [link](https://github.com/LSSTDESC/imSim/wiki/tree_ring_validation) <br> TA set of 20 frequencies and an amplitude that increases as the fourth power of the radius are used to generate doping-induced area distortions. A set of two amplitude levels are used to simulate a hybrid focal plane. |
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

All of the system throughputs are recorded in [baseline](https://github.com/lsst/throughputs/tree/master/baseline).  This information is copied from the System Engineering database.  More information can be found in the [REAMDE](https://github.com/lsst/throughputs/blob/master/baseline/README.md) file. In that directory you can find a graphical representation of the total throughput along with datafile representing each component and the total throughput. The file representing each throughput curve is referenced below.

[It looks like the README might be a bit out of date with the files.. We need more research then we can add more information to a detailed page for each]

| Effect   | Implementation | Data/Model Source | Short desc. | Validation Page & Notes |
| -------- | ------------   | ----------------- | ----------- | ----------------------- |
| Camera QE and AR  | detector.dat | SysEngineering 1.1 | Expected response (QE response + AR coatings) of the CCDs provided by each of the two vendors under consideration. | We expect a merge from the SysEng database very soon.|
| Lens | lens[1,2,3].dat | SysEngineering 1.1 | Combination of fused silicon and BroadBand AntiReflective (BBAR) coatings| |
| Filters | filter[u,g,r,i,z,y].dat | SysEngineering 1.1 | Filter throughput in each band (from manufacturer?)||
| Mirrors| m[1,2,3].dat | SysEngineering 1.1 | Reflectivity curve for each mirror||
| Atmosphere| atmosphere_std.dat <br>  atmosphere_10.dat| SysEngineering 1.1 |MODTRAN based standard US atmosphere with Aerosols added.| Both typical (standard) throughput with airmass X=1.2 and optimum X=1.0 files are provided |
| Total | total[u,g,r,i,z,y].dat | SysEngineering 1.1 | The total throughput by band||

[What about darsky.dat? Do we use this, now that we have the ESO model? Or is this used by OpSim?  Should we include it?  What is hardware[u,g,r,i,z,y].dat?]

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
