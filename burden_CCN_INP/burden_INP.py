#! Script provided by Mereike Müller created during her Master work at TROPOS
#! Many parts of the script were taken from Hartmann et al. (2025)
#! Also see original notebook from Mareike "Marine_Poly_Calculation_B24bend.ipynb"
from netCDF4 import Dataset
import numpy as np
import os

file_name_base = '/work/bb1005/b381361/my_experiments/ac3_arctic/'
file_name_base_wind = '/scratch/b/b383238/'
path = '/work/bb1005/b381361/echam_postproc/transform_echam_lev/immersed_droplets/pmoa/'

### file name base and physical parameters
T = -15  # (-15., -16., -18., -20.) # degC
rho_dust = 2650.e0  # kg m-3
Rho_pbap = 1300.  # kg m-3
rho_ss = 2160.  # kg m-3

def compute_burden_inp_dust():
    months_all = [f"{year}{month:02d}" for year in range(1991, 2020) for month in range(1, 13)]

    for date in months_all:
        print(f"\nProcessing date: {date}")

        # pressure levels
        files_plev = os.path.join(path, f'ac3_arctic_{date}_pmoa_immerse_plev.nc')
        ncdfdataset = Dataset(files_plev)
        press = ncdfdataset.variables['plev'][:]

        # Find 700 hPa level index
        idx_850 = np.argmin(np.abs(press - 85000))  # nearest level to 700 hPa

        # vphysc: airmass
        file_physc = os.path.join(file_name_base, f"ac3_arctic_{date}.01_vphysc.nc")
        ncdfdataset = Dataset(file_physc)
        airmass = ncdfdataset.variables['grmassm1'][:, idx_850:, :, :].squeeze()
        lat = ncdfdataset.variables['lat'][:]
        lon = ncdfdataset.variables['lon'][:]
        lons, lats = np.meshgrid(lon, lat)
        time = ncdfdataset.variables['time'][:]

        # tracer
        file_tracer = os.path.join(file_name_base, f"ac3_arctic_{date}.01_tracer.nc")
        ncdfdataset = Dataset(file_tracer)
        m_du_aci = ncdfdataset.variables['DU_AI'][:, idx_850:, :, :].squeeze()
        m_du_coi = ncdfdataset.variables['DU_CI'][:, idx_850:, :, :].squeeze()
        n_aci = ncdfdataset.variables['NUM_AI'][:, idx_850:, :, :].squeeze()
        n_coi = ncdfdataset.variables['NUM_CI'][:, idx_850:, :, :].squeeze()
        area = ncdfdataset.variables['gboxarea'][:, :, :].squeeze()

        # ACI
        r_aci = np.where(n_aci > 0, ((m_du_aci / n_aci / rho_dust) * (3. / 4. / np.pi)) ** (1. / 3.), 0)
        nsxS_aci = np.exp(150.577 - 0.517 * (T + 273.15)) * 4.0 * np.pi * r_aci ** 2
        f_ice_aci = 1 - np.exp(-nsxS_aci)
        N_aci = np.nansum(f_ice_aci * n_aci * airmass, axis=1) / area

        # COI
        r_coi = np.where(n_coi > 0, ((m_du_coi / n_coi / rho_dust) * (3. / 4. / np.pi)) ** (1. / 3.), 0)
        nsxS_coi = np.exp(150.577 - 0.517 * (T + 273.15)) * 4.0 * np.pi * r_coi ** 2
        f_ice_coi = 1 - np.exp(-nsxS_coi)
        N_coi = np.nansum(f_ice_coi * n_coi * airmass, axis=1) / area

        N_INP_dust = N_aci + N_coi  # [1/m²] – Burden pro m^2 (Säule)

        output_dir = './INP/Dust/'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, f'ac3_arctic_{date}_inp_dust_850hPa_burden_flux.nc')

        with Dataset(output_file, 'w', format='NETCDF4') as nc_out:
            # Dimensionen
            nc_out.createDimension('time', len(time))
            nc_out.createDimension('lat', len(lat))
            nc_out.createDimension('lon', len(lon))

            # Variablen definieren
            time_var = nc_out.createVariable('time', 'f4', ('time',))
            lat_var = nc_out.createVariable('lat', 'f4', ('lat',))
            lon_var = nc_out.createVariable('lon', 'f4', ('lon',))

            # Koordinaten befüllen
            time_var[:] = time
            lat_var[:] = lat
            lon_var[:] = lon

            # Metadaten
            time_var.units = ncdfdataset.variables['time'].units
            lat_var.units = 'degrees_north'
            lon_var.units = 'degrees_east'

            # INP burden
            inp_burden_var = nc_out.createVariable('INP_burden', 'f4', ('time', 'lat', 'lon'), zlib=True)
            inp_burden_var.units = '#/m2'
            inp_burden_var.long_name = 'Total Ice Nucleating Particle burden mineral dust'
            inp_burden_var[:] = N_INP_dust

            print(f"✓ Saved INP burden and flux to {output_file}")


        m_poly_acs = ncdfdataset.variables['POL_AS'][:, idx_850:, :, :].squeeze()

def compute_burden_inp_marine():
    months_all = [f"{year}{month:02d}" for year in range(1993, 2019) for month in range(1, 13)]

    for date in months_all:
        print(f"\nProcessing date: {date}")

    file_name_base = '/work/bb1005/b381361/my_experiments/ac3_arctic/'
    file_name_base_wind = '/scratch/b/b383238/'

    Temperatures = (-15., -16., -18., -20.)  # degC
    rho_ss = 2160.  # kg m-3

    type = 'B24bend'  # or 'McCluskey18'
    fac_m_tot_2_m_C = 0.4

    # B24bend parameterization
    if type == 'B24bend':
        T_mar = []
        nm_shift = []
        filepath = '/home/b/b383238/Nbooks/SBM_B24bend.csv'
        with open(filepath, 'r') as inp:
            contents = inp.readlines()
        for j in range(1, len(contents)):  # skip header
            split_str = contents[j].split(';')
            T_mar.append(float(split_str[0]))
            nm_shift.append(max(float(split_str[2]), 0.0))

    # === Load physics data ===
    date = "201001"
    file_physc = os.path.join(file_name_base, f"ac3_arctic_{date}.01_vphysc.nc")
    ncdfdataset = Dataset(file_physc)
    airmass = ncdfdataset.variables['grmassm1'][:, :, :, :].squeeze()
    lat = ncdfdataset.variables['lat'][:]
    lon = ncdfdataset.variables['lon'][:]
    lons, lats = np.meshgrid(lon, lat)
    time = ncdfdataset.variables['time'][:]

    # === Load tracers ===
    file_tracer = os.path.join(file_name_base, f"ac3_arctic_{date}.01_tracer.nc")
    ncdfdataset = Dataset(file_tracer)
    m_poly_acs = ncdfdataset.variables['POL_AS'][:, :, :, :].squeeze()
    m_poly_cos = ncdfdataset.variables['POL_CS'][:, :, :, :].squeeze()
    n_acs = ncdfdataset.variables['NUM_AS'][:, :, :, :].squeeze()
    n_cos = ncdfdataset.variables['NUM_CS'][:, :, :, :].squeeze()
    area = ncdfdataset.variables['gboxarea'][:, :, :].squeeze()
    # read lats and lons (representing centers of grid boxes).
    lats = ncdfdataset.variables['lat'][:]
    lons = ncdfdataset.variables['lon'][:]
    len_lat = len(lats)
    len_lon = len(lons)
    n_time = len(n_acs[:, 0, 0])

    # wind
    file_wind = os.path.join(file_name_base_wind, f"ac3_arctic_{date}.01_v_pl.nc")
    ncdfdataset = Dataset(file_wind)
    pressure = ncdfdataset.variables['plev'][:]  # [level]
    v_wind = ncdfdataset.variables['v'][:]  # [time, level, lat, lon]

    # Find 850 hPa level index
    idx_850 = np.argmin(np.abs(pressure - 85000))  # nearest level to 850 hPa
    v_850 = v_wind[idx_850, :, :, :]  # mean over time

    # === Calculate marine INP ===
    for T in Temperatures:
        print(f"Calculating for T = {T} °C")

        f_ice = np.zeros((n_time, len_lat, len_lon))

        # ACS
        if type == 'McCluskey18':
            r_acs = np.where(n_acs > 0,
                             ((m_poly_acs / n_acs / rho_ss) * (3. / 4. / np.pi)) ** (1. / 3.),
                             0)
            nsxS_acs = np.where(T <= -10.0,
                                np.exp(-0.545 * T + 1.0125) * 4.0 * np.pi * r_acs ** 2,
                                0)
            f_ice_acs = 1 - np.exp(-nsxS_acs)
        elif type == 'B24bend':
            if T >= T_mar[-1]:
                for iT in range(len(T_mar)):
                    if T == T_mar[iT]:
                        f_ice_acs = nm_shift[iT] * m_poly_acs * 1e06 * fac_m_tot_2_m_C / n_acs
                        break
            else:
                f_ice_acs = nm_shift[-1] * m_poly_acs * 1e06 * fac_m_tot_2_m_C / n_acs

        # COS
        if type == 'McCluskey18':
            r_cos = np.where(n_cos > 0,
                             ((m_poly_cos / n_cos / rho_ss) * (3. / 4. / np.pi)) ** (1. / 3.),
                             0)
            nsxS_cos = np.where(T <= -10.0,
                                np.exp(-0.545 * T + 1.0125) * 4.0 * np.pi * r_cos ** 2,
                                0)
            f_ice_cos = 1 - np.exp(-nsxS_cos)
        elif type == 'B24bend':
            if T >= T_mar[-1]:
                for iT in range(len(T_mar)):
                    if T == T_mar[iT]:
                        f_ice_cos = nm_shift[iT] * m_poly_cos * 1e06 * fac_m_tot_2_m_C / n_cos
                        break
            else:
                f_ice_cos = nm_shift[-1] * m_poly_cos * 1e06 * fac_m_tot_2_m_C / n_cos

        # Total marine INP
        N_INP = (np.nansum(f_ice_acs * n_acs * airmass, axis=1)
                 + np.nansum(f_ice_cos * n_cos * airmass, axis=1)) / area

        v_850 = v_wind[:, idx_850, :, :]  # shape: [time, lat, lon]

        # 12-hourly INP flux in meridional direction [#/m/s]
        inp_flux_v = v_850 * N_INP  # same shape: [time, lat, lon]

        # print(f"Monat {i+1}: INP min/max [#/m²]:", N_INP_marine.min(), N_INP_marine.max())

        output_dir = '/work/bb1005/b383238/INP/Marine/'
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, f'ac3_arctic_{date}_inp_marine_burden_flux.nc')

        with Dataset(output_file, 'w', format='NETCDF4') as nc_out:
            # Dimensionen
            nc_out.createDimension('time', len(time))
            nc_out.createDimension('lat', len(lat))
            nc_out.createDimension('lon', len(lon))

            # Variablen definieren
            time_var = nc_out.createVariable('time', 'f4', ('time',))
            lat_var = nc_out.createVariable('lat', 'f4', ('lat',))
            lon_var = nc_out.createVariable('lon', 'f4', ('lon',))

            # Koordinaten befüllen
            time_var[:] = time
            lat_var[:] = lat
            lon_var[:] = lon

            # Metadaten
            time_var.units = ncdfdataset.variables['time'].units
            lat_var.units = 'degrees_north'
            lon_var.units = 'degrees_east'

            # INP burden
            inp_burden_var = nc_out.createVariable('INP_burden', 'f4', ('time', 'lat', 'lon'), zlib=True)
            inp_burden_var.units = '#/m2'
            inp_burden_var.long_name = 'Total Ice Nucleating Particle burden marine polysaccharides'
            inp_burden_var[:] = N_INP

            # Meridionaler Fluss
            inp_flux_var = nc_out.createVariable('INP_meridional_flux', 'f4', ('time', 'lat', 'lon'), zlib=True)
            inp_flux_var.units = '#/m s'
            inp_flux_var.long_name = 'Meridional INP flux marine polysaccharides 850 hPa wind'
            inp_flux_var[:] = inp_flux_v

            print(f"✓ Saved INP burden and flux to {output_file}")


if __name__ == '__main__':
    compute_burden_inp_marine()
    compute_burden_inp_dust()