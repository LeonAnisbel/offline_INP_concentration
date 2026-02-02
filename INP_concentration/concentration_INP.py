#! Script taken from Hartmann et al. (2025) and modified to consider polysaccharides from ECHAM6.3-HAM2.3
#! implemented by Leon-Marcos et al. 2025
from netCDF4 import Dataset
import numpy as np
import os

from utils_functions import global_vars

file_name_base = global_vars.file_name_base
output_dir = global_vars.output_dir
os.makedirs(output_dir, exist_ok=True)

Temperatures = (-15., -16., -18., -20.)  # degC
rho_ss = 2160.  # kg m-3
rho_moa = 1601.  # kg m-3
rho_du = 2650.  # kg m-3
rho_oc = 2000.
rho_bc = 2000.
fac_m_tot_2_m_C = 0.4
type = global_vars.type
sigma_acs = 1.59
sigma_cos = 2.

# === Read B24bend param ===
if type == 'B24bend':
    T_mar = []
    nm_shift = []
    filepath = './SBM_B24bend.csv'
    with open(filepath, 'r') as inp:
        contents = inp.readlines()
    for j in range(1, len(contents)):  # skip header
        split_str = contents[j].split(';')
        T_mar.append(float(split_str[0]))
        nm_shift.append(max(float(split_str[2]), 0.0))

months_all = [f"{year}{month:02d}" for year in range(1991, 2019) for month in range(1, 13)]

for date in months_all:
    print(f"\nProcessing date: {date}")

    # === Load tracers ===
    file_tracer = os.path.join(file_name_base, f"ac3_arctic_{date}.01_tracer.nc")
    ncdfdataset = Dataset(file_tracer)
    m_poly_acs = ncdfdataset.variables['POL_AS'][:,46,:,:].squeeze()    # kg kg-1
    m_poly_cos = ncdfdataset.variables['POL_CS'][:,46,:,:].squeeze()
    n_acs = ncdfdataset.variables['NUM_AS'][:,46,:,:].squeeze()         # 1 kg-1
    n_cos = ncdfdataset.variables['NUM_CS'][:,46,:,:].squeeze()
    lat = ncdfdataset.variables['lat'][:]
    lon = ncdfdataset.variables['lon'][:]
    lons, lats = np.meshgrid(lon, lat)
    time = ncdfdataset.variables['time'][:]
    n_time, n_lat, n_lon = m_poly_acs.shape

    # === Load other tracers in soluble mode ===
    m_prot_acs = ncdfdataset.variables['PRO_AS'][:, 46, :, :].squeeze()
    m_prot_cos = ncdfdataset.variables['PRO_CS'][:, 46, :, :].squeeze()
    m_lipi_acs = ncdfdataset.variables['LIP_AS'][:, 46, :, :].squeeze()
    m_lipi_cos = ncdfdataset.variables['LIP_CS'][:, 46, :, :].squeeze()
    m_moa_acs = m_poly_acs + m_prot_acs + m_lipi_acs
    m_moa_cos = m_poly_cos + m_prot_cos + m_lipi_cos
    m_ss_acs = ncdfdataset.variables['SS_AS'][:, 46, :, :].squeeze()
    m_ss_cos = ncdfdataset.variables['SS_CS'][:, 46, :, :].squeeze()
    m_du_acs = ncdfdataset.variables['DU_AS'][:, 46, :, :].squeeze()
    m_du_cos = ncdfdataset.variables['DU_CS'][:, 46, :, :].squeeze()
    m_oc_acs = ncdfdataset.variables['OC_AS'][:, 46, :, :].squeeze()
    m_oc_cos = ncdfdataset.variables['OC_CS'][:, 46, :, :].squeeze()
    m_bc_acs = ncdfdataset.variables['BC_AS'][:, 46, :, :].squeeze()
    m_bc_cos = ncdfdataset.variables['BC_CS'][:, 46, :, :].squeeze()

    # calculate PCHO/SS fraction
    m_poly_acs_nan = np.where(m_poly_acs > 1e-15, m_poly_acs, 0.0)
    m_ss_acs_nan = np.where(m_ss_acs > 1e-15, m_ss_acs, 0.0)
    m_poly_cos_nan = np.where(m_poly_cos > 1e-20, m_poly_cos, 0.0)
    m_ss_cos_nan = np.where(m_ss_cos > 1e-20, m_ss_cos, 0.0)

    pol_ss_frac_acs = 100 * np.divide(m_poly_acs_nan, m_ss_acs_nan, out=np.zeros_like(m_poly_acs_nan),
                                      where=m_ss_acs_nan != 0)
    pol_ss_frac_cos = 100 * np.divide(m_poly_cos_nan, m_ss_cos_nan, out=np.zeros_like(m_poly_cos_nan),
                                      where=m_ss_cos_nan != 0)

    # === Allocate arrays for all T ===
    N_INP_allT = np.zeros((len(Temperatures), n_time, n_lat, n_lon))

    # volume of MOA in the
    # OR use MOA immerse variable from the model that already did this
    # KEEP in mind new name
    # vol_poly_acs = m_poly_acs / rho_moa
    # vol_moa_acs = m_moa_acs / rho_moa
    # vol_tot_acs = (m_moa_acs / rho_moa +
    #                m_ss_acs / rho_ss +
    #                m_du_acs / rho_du +
    #                m_oc_acs / rho_oc +
    #                m_bc_acs / rho_bc)
    # n_moa_acs = n_acs * (vol_moa_acs/vol_tot_acs) ** (2 / 3)  # following Hoose et al. 2008 and Huang et al. 2018
    # n_poly_acs = n_acs * (vol_poly_acs/vol_tot_acs) ** (2 / 3)  # following Hoose et al. 2008 and Huang et al. 2018
    #
    #
    # vol_moa_cos = m_moa_cos / rho_moa
    # vol_poly_cos = m_poly_cos / rho_moa
    # vol_tot_cos = (m_moa_cos / rho_moa +
    #                m_ss_cos / rho_ss +
    #                m_du_cos / rho_du +
    #                m_oc_cos / rho_oc +
    #                m_bc_cos / rho_bc)
    # n_moa_cos = n_cos * (vol_moa_cos/vol_tot_cos) ** (2 / 3)  # following Hoose et al. 2008 and Huang et al. 2018
    # n_poly_cos = n_cos * (vol_poly_cos/vol_tot_cos) ** (2 / 3)  # following Hoose et al. 2008 and Huang et al. 2018


    specie_name = global_vars.specie_name
    if type == 'McCluskey18' and global_vars.poly_only:
        m_marine_acs = m_poly_acs
        m_marine_cos = m_poly_cos
        n_marine_acs = n_acs#n_poly_acs
        n_marine_cos = n_cos#n_poly_cos
    else:
        m_marine_acs = m_moa_acs
        m_marine_cos = m_moa_cos
        n_marine_acs = n_acs#n_moa_acs
        n_marine_cos = n_cos#n_moa_cos
    n_poly_acs = n_acs
    n_poly_cos = n_cos

    # === Calculate marine INP for each T ===
    for iT, T in enumerate(Temperatures):
        print(f"  -> T = {T} °C")

        # ACS
        if type == 'McCluskey18':
            # r_acs = ((m_moa_acs / n_acs / rho_moa) * (3. / 4. / np.pi))**(1. / 3.)
            r_acs = (((m_marine_acs / n_marine_acs / rho_moa) * (3. / np.pi)) ** (1. / 3.) *
                     np.exp(-3*np.log(sigma_acs)**2/2))
            # nsxS_acs = np.zeros((n_time, n_lat, n_lon))
            # if T <= -10.0:
            #     print('entered McCluskey18 for T<-10')
            ns = np.exp(-0.545 * T + 1.0125) #nucleation site density m-2
            # nsxS_acs = ns * 4.0 * np.pi * r_acs ** 2   # m-2 * m2 mean surface area per particle
            nsxS_acs = ns * (4.0 * np.pi * r_acs ** 2  * np.exp(2*np.log(sigma_acs)**2))  # m-2 * m2 mean surface area per particle
            f_ice_acs = 1 - np.exp(-nsxS_acs)
        elif type == 'B24bend':
            # m_poly_acs = m_ss_acs*0.5/100
            if T >= T_mar[-1]:
                for j, T_csv in enumerate(T_mar):
                    if T == T_csv:
                        f_ice_acs = nm_shift[j] * m_poly_acs * 1e06 * fac_m_tot_2_m_C / n_poly_acs
                        break
            else:
                f_ice_acs = nm_shift[-1] * m_poly_acs * 1e06 * fac_m_tot_2_m_C / n_poly_acs

        # COS
        if type == 'McCluskey18':
            # r_cos = ((m_moa_cos / n_cos / rho_moa) * (3. / 4. / np.pi))**(1. / 3.)
            r_cos = ((m_marine_cos / n_marine_cos / rho_moa) * (3. / np.pi)) ** (1. / 3.) * np.exp(-3*np.log(sigma_cos)**2/2)
            # nsxS_cos = np.zeros((n_time, n_lat, n_lon))
            # if T <= -10.0:
            ns = np.exp(-0.545 * T + 1.0125) #nucleation site density m-2
            # nsxS_cos = np.exp(-0.545*T + 1.0125) * 4.0 * np.pi * r_cos**2
            nsxS_cos = ns * (4.0 * np.pi * r_cos ** 2  * np.exp(2*np.log(sigma_cos)**2))
            f_ice_cos = 1 - np.exp(-nsxS_cos)

        elif type == 'B24bend':
            # m_poly_cos = m_ss_cos*0.1/100
            if T >= T_mar[-1]:
                for j, T_csv in enumerate(T_mar):
                    if T == T_csv:
                        f_ice_cos = nm_shift[j] * m_poly_cos * 1e06 * fac_m_tot_2_m_C / n_poly_cos # IS THIS FROZEN FRACTION ???
                        break
            else:
                f_ice_cos = nm_shift[-1] * m_poly_cos * 1e06 * fac_m_tot_2_m_C / n_poly_cos

        # concentration [#/m3]
        if type == 'McCluskey18':
            N_INP = (np.nansum(f_ice_acs * n_marine_acs, axis=0)  # total monthly values
                     + np.nansum(f_ice_cos * n_marine_cos, axis=0))
        elif type == 'B24bend':
            N_INP = (np.nansum(f_ice_acs * n_poly_acs, axis=0)  # total monthly values
                     + np.nansum(f_ice_cos * n_poly_cos, axis=0))
        N_INP_allT[iT] = N_INP/n_time  # monthly average

    # === Save NetCDF ===
    output_file = os.path.join(output_dir, f'ac3_arctic_{date}_{type}_{specie_name}_inp_marine_concentration.nc')
    with Dataset(output_file, 'w', format='NETCDF4') as nc_out:
        nc_out.createDimension('time', n_time)
        nc_out.createDimension('lat', n_lat)
        nc_out.createDimension('lon', n_lon)
        nc_out.createDimension('temperature', len(Temperatures))

        time_var = nc_out.createVariable('time', 'f4', ('time',))
        lat_var = nc_out.createVariable('lat', 'f4', ('lat',))
        lon_var = nc_out.createVariable('lon', 'f4', ('lon',))
        temp_var = nc_out.createVariable('temperature', 'f4', ('temperature',))

        time_var[:] = time
        lat_var[:] = lat
        lon_var[:] = lon
        temp_var[:] = Temperatures

        time_var.units = ncdfdataset.variables['time'].units
        lat_var.units = 'degrees_north'
        lon_var.units = 'degrees_east'
        temp_var.units = 'degC'

        inp_burden_var = nc_out.createVariable('INP_concentration', 'f4',
                                              ('temperature','time','lat','lon'), zlib=True)
        inp_burden_var.units = '#/m3'
        inp_burden_var.long_name = 'Marine INP concentration (for each T)'
        inp_burden_var[:] = N_INP_allT

    print(f"✓ Saved to {output_file}")


    # Save pol_ss rate
    output_file = os.path.join(output_dir, f'ac3_arctic_{date}_{type}_{specie_name}_PCHO_SS_ratio.nc')
    with Dataset(output_file, 'w', format='NETCDF4') as nc_out:
        nc_out.createDimension('time', n_time)
        nc_out.createDimension('lat', n_lat)
        nc_out.createDimension('lon', n_lon)

        time_var = nc_out.createVariable('time', 'f4', ('time',))
        lat_var = nc_out.createVariable('lat', 'f4', ('lat',))
        lon_var = nc_out.createVariable('lon', 'f4', ('lon',))

        time_var[:] = time
        lat_var[:] = lat
        lon_var[:] = lon

        time_var.units = ncdfdataset.variables['time'].units
        lat_var.units = 'degrees_north'
        lon_var.units = 'degrees_east'

        ratio_acs = nc_out.createVariable('ratio_acs', 'f4',
                                          ('time', 'lat', 'lon'), zlib=True)
        ratio_acs.units = ' '
        ratio_acs.long_name = 'PCHO/SS ratio for accumulation mode'
        ratio_acs[:] = pol_ss_frac_acs

        ratio_cos = nc_out.createVariable('ratio_cos', 'f4',
                                          ('time', 'lat', 'lon'), zlib=True)
        ratio_cos.units = ' '
        ratio_cos.long_name = 'PCHO/SS ratio for coarse mode'
        ratio_cos[:] = pol_ss_frac_cos

    print(f"✓ Saved to {output_file}")
