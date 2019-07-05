Note you can also edit this wiki externally by cloning the repo: https://github.com/LSSTDESC/imSim.wiki.git

## Overall approach

Note: issues organized in categories/status can be found in [imSim issue Tracking Board](https://github.com/LSSTDESC/imSim/projects/1).

This wiki is for hosting design documents, planning documentation and links to relevant issues for the imSim redesign.

Our redesign is fallowing a basic pattern developed at the meeting in Berkeley.

Here were the initial slides from Berkeley 2019 meeting are here [UCB 2019](https://docs.google.com/presentation/d/1Gjv2SaUFvreR9COHymhN6hg8xHQJnNs2gs38HUi7A6k/edit?usp=sharing)
(I think there were also some notes.. but it was probably a google document so I can't find it :( )

Decisions made were to (see below for more details):

-  Have a new high performance instance catalog format. Since that time we have also decided to let imSim additionally run from a new product called a Sky Catalog (SC) that would be produced by the CS team from CosmoDCx + stars etc. 

- Collect the photons from each object and put them into a pool to rain into the silicon model
- Speed putting the photons into the silicon with an OpenMP approach.
- Incorporate the code driving code now in the simsGalSimInterface into the main imSim codebase.
- When possible try to reduce or optionally remove dependence on external LSST dependencies.

## Components

### New Sky and instance Catalogs

Relevant Issues:

[#71](../issues/71)
[#222](../issues/222)

Instance Catalogs (IC)s should be in binary format with bi-directional text file converters.  When reading an instance catalog all components of an object should be presented to imSim at the same time and the amount of used memory can be limited to a fixed value. 

A new data product called a Sky Catalog (SC) will also be usable.  These data file(s) will contain descriptions all of the objects we would want to simulate on the sky. It will be split up into sky chunks which only covers what we want to simulate. It will have all of the information for the objects that we want to simulate, critically including the proper motion and transient variability parameters. The SCs can be distributed Using a pared down OpSim database file we can drive running imSim from that file.

imSim will have the option of either producing instance catalogs from the sky catalog (which can then be run) or it will be able to be run directly on the sky catalog itself. Produced instance catalogs can be used for checks of input used and also for running in lighter weight environments with resource limitations. Users will also be able to continue to create and run with instance catalogs for non DC scale simulation work where they have made the instance catalogs by hand or by some other program.

### Batoid and raytracing

Relevant Issues:

[#10](../issues/10)

### Modification of object drawing to return photon list

Relevant Issues:

[#201](../issues/201)
[#214](../issues/214)

Currently imSim draws each sensor in parallel with the objects being added as postage stamps to the larger image.  This means we have to hold all the objects in memory to be used, and has the drawback that the photons from different objects are not properly physically mixed. 

In the new design each object will be passed via multi-processing to the GalSim photon shooting algorithm and all of the photons will be collected into a single pool for raining down on the sensors using openMP.

### Parallelization of sensor accumulation with openMP.

[GalSim #?]()

### Absorption of sims_galSimInterface code

### Multi-sensor type infrastructure

## Design considerations

### Photon Counting Studies

[#214](../issues/214)

## Physics and feature requests and connection to issues.