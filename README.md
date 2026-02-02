# INP concentration and online computed aerosol-cloud quantities
> This project was created to analysed cloud-aerosol-related parameters. It computes offline marine INP based on ECHAM6.3-HAM2.3 model tracers.
> Parts of the code are built upon the published scripts by [Hartmann et al. (2025)](https://pubs.acs.org/doi/10.1021/acs.est.4c08014)
> The model output data to run the scripts are archived on Levante HPC computing system. 

### Plot particles immersed in droplets
* Run [run_main.sh](particles_immersed_in_droplets/run_main.sh) (on levante) or [Vertical_cross_section_immersed_PMOA.py](particles_immersed_in_droplets/Vertical_cross_section_immersed_PMOA.py) 
to read and plot the vertical crossed-section as a zonal mean of PMOA and Dust immersed particles in cloud droplets from ECHAM6.3-HAM2.3 results.

### CCN and INP burden
* Run [run_burden.sh](burden_CCN_INP/run_burden.sh) (on levante) or [burden_INP.py](burden_CCN_INP/burden_INP.py) to compute offline INP burden due to Dust and polysaccharides. It creates .nc files with this quantities 
* Run [read_INP_burden.py](burden_CCN_INP/read_INP_burden.py) to create global plots of INP burden for Dust and PCHO (polysaccharides) and the ratio PCHO/Dust. It also creates seasonal plots over the Arctic

* Run [run_burden_CCN.sh](burden_CCN_INP/run_burden_CCN.sh) (on levante), [burden_CCN.py](burden_CCN_INP/burden_CCN.py) or [burden_CCN_with_PMOA.py](burden_CCN_INP/burden_CCN_with_PMOA.py) 
to compute offline CCN burden (based on Köhler curve for various supersaturation). It creates .nc files with this quantities 
* Run [read_CCN_burden.py](burden_CCN_INP/read_CCN_burden.py) to create plots of global CCN and seasonally averaged values for the Arctic

#### Contributions
- Bernd Heinold Dr. (senior scientist at TROPOS, Leipzig, Germany) - provided the scripts for the CCN computation which were modified in this project
- Mareike Müller M.Sc. and Bernd Heinold Dr. - provided the scripts for the INP burden computation which were modified in this project

### INP concentration due to polysaccharides 
* Run [concentration_INP.py](INP_concentration/concentration_INP.py) to compute INP concentration based on the aerosol mass at the 
lowermost model level following McCluskey et al. (2018) for all PMOA and [Hartmann et al. (2025)](https://pubs.acs.org/doi/10.1021/acs.est.4c08014) for polysaccharide-like group (PCHO in [Leon-Marcos et al. 2025](https://doi.org/10.5194/gmd-18-4183-2025)). 
The script creates .nc files with the INP concentrations and the desire scheme can be set in global_vars.py (type). The code corresponding to the parameterization was taken from the publicly available repository on [Zenodo](https://zenodo.org/records/10423597). 
* Run [read_INP_concentration.py](INP_concentration/read_INP_concentration.py) to create global maps of INP concentration as well as seasonal Arctic plots for the results of the desired scheme set in global_vars.py (type).


