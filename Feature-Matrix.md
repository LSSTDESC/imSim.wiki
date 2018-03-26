This summary table should give a high level overview of effects.  For detailed information please make/link to a subpage or appropriate reference.

### Sensor Effects

| Effect           | Implemented | Code Loc | Data/Model Source | Short desc. | Validation ref | Notes |
| --------         | ------------| -------  | ----------------- | ----------- | ---------- | ----- |
| Brighter Fatter  | Yes         |   Implemented in GalSim(link)  | BF slopes measured on TS-X See LCA-XXX| GalSim reads in output from full electrostatic solver and does linear interpolation | See page link| | 
| Tree Rings       | Yes         |   tree_rings.py       |  Data Taken at BNL on sensor XXX. 4 Sets of treerings can be found here.|    FFT of BNL data is used to synthesize a sum of sinusoids with amplitude XXX. | See Page [link](https://github.com/LSSTDESC/imSim/wiki/tree_ring_validation)          | Two amplitude levels used to simulate hybrid focal plane. |
| CTE              | Yes         |  camera_readout.py        |                   |                   |            | |
| Noise Rate | Yes| camera_readout.py| | | | Noise rate is YYY|
| Xtalk | Yes |  camera_readout.py | Unknown | || xtalk values come from PhoSim segmentation.txt. A notebook for parsing the file can be found [here](https://github.com/LSSTDESC/DC2_Repo/blob/master/Notebooks/PhoSim%20Instrumental%20Configuration.ipynb) |
| Hot Pixels/Rows  | Yes(*)         |          |                   |                   |            | We will mask locations without actually simulating them.|
| Fringing         | No          |          |                   |                   |            | Some formalism and a standalone simulation [here](https://confluence.slac.stanford.edu/pages/viewpage.action?pageId=215845587). The hooks to implement code for this in exist now in the GalSim API (more info needed) |
| Cosmic Rays      | Yes         | cosmic_rays.py   |Template data taken from ITL test stands at UofA.   | | | We should normalize to mountain level. |
| Edge rolloff     | No         |          |                   |                   |            | |
| Bleeding         | No         |          |    Test stand at Davis. Specialized bleed run.               |                    | |Current tests are exploring behavior at the midline for ITL and E2V sensors |

### Sky Model

### Atmospheric model

### Optical model

| Effect           | Implemented | Code Loc | Data/Model Source | Short desc. | Validation ref | Notes |
| --------         | ------------| -------  | ----------------- | ----------- | ---------- | ----- |
| Vignetting  | No         |          |                   |                   |            | |
| Ghosts  | No         |          |                   |                   |            | Not currently possible|
| Abberated optics  | Yes         |          |   Sensitivity matrix from LSST SE LCA-XXX                |    Difference from AO corrected mean represented as a sum of zernikes contributing a phase screen.               |            |  |

### Calibration Products
