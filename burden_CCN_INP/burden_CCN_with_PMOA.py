# coding=utf-8
#! Script provided by Dr. Bernd Heinold (TROPOS) for the offline computation of CCN and adapted to consider
#! primary marine organic aerosol (PMOA)
import matplotlib
matplotlib.use('Agg')
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.colors import ListedColormap
import numpy as np
from netCDF4 import num2date, Dataset, date2index
from scipy.special import erfc
import os

file_name_base = '/work/bb1005/b381361/my_experiments/ac3_arctic/'
file_name_base_wind = '/scratch/b/b383238/'

# custom colormap
col1 = matplotlib.cm.get_cmap('Greys', 128)
col2 = matplotlib.cm.get_cmap('Blues', 128)
col3 = matplotlib.cm.get_cmap('Oranges', 128)
col4 = LinearSegmentedColormap.from_list('Yellows', [(0, 'gold'), (1, 'white')], N=128)

newcolors = np.vstack((
    col1(np.linspace(0, 0.5, 8)),
    col2(np.linspace(0.2, 0.8, 8)),
    col3(np.linspace(0.2, 0.8, 8)),
    col4(np.linspace(0, 1, 8))
))
mymap = ListedColormap(newcolors, name='customMap')

months_all = [f"{year}{month:02d}" for year in range(2009, 2019) for month in range(1, 13)]

for date in months_all:
    print(f"\nProcessing date: {date}")

    # load files and specify physical constants
    file_echam = os.path.join(file_name_base, f"ac3_arctic_{date}.01_echam.nc")
    ncdfdataset = Dataset(file_echam)

    Temp2 = ncdfdataset.variables['temp2'][:]  # shape: (time, lat, lon)
    lev = ncdfdataset.variables['lev'][:]      # already used elsewhere
    Temp = np.repeat(Temp2[:, np.newaxis, :, :], len(lev), axis=1)  # shape: (time, lev, lat, lon)
    print('Temp: ', Temp.min(), Temp.max())

    time = ncdfdataset.variables['time'][:]
    lon = ncdfdataset.variables['lon'][:]
    lat = ncdfdataset.variables['lat'][:]
    lons, lats = np.meshgrid(lon, lat)
    lev = ncdfdataset.variables['lev'][:]

    # wind
    file_wind = os.path.join(file_name_base_wind, f"ac3_arctic_{date}.01_v_pl.nc")
    ncdfdataset = Dataset(file_wind)
    pressure = ncdfdataset.variables['plev'][:]  # [level]
    v_wind = ncdfdataset.variables['v'][:]  # [time, level, lat, lon]

    # Find 850 hPa level index
    idx_850 = np.argmin(np.abs(pressure - 85000))  # nearest level to 850 hPa

    mode = ('KS', 'AS', 'CS')
    sigma = (1.59, 1.59, 2.0)
    nSat = 5
    Smax = (0.0005, 0.001, 0.002, 0.005, 0.01)
    col = ('chartreuse', 'forestgreen', 'turquoise', 'steelblue', 'navy')

    Rho_water = 1000
    SurfTen = 0.075
    MolWeight_water = 0.018
    Rgas = 8.314

    Kap_su = 0.6
    Kap_bc = 0.
    Kap_oc = 0.1
    Kap_moa = 0.1
    Kap_ss = 1.0
    Kap_du = 0.
    Kap_na2so4 = 0.95

    Rho_su = 1841.
    Rho_bc = 2000.
    Rho_oc = 2000.
    Rho_ss = 2165.
    Rho_moa = 1601.
    Rho_du = 2650.
    Rho_Na2SO4 = 2680.
    wNaCl = 58.443
    wSO4 = 96.0576
    wNa2SO4 = 142.0376
    wH2SO4 = 98.0734

    file_tracer = os.path.join(file_name_base, f"ac3_arctic_{date}.01_tracer.nc")
    tracer = Dataset(file_tracer)

    file_physc = os.path.join(file_name_base, f"ac3_arctic_{date}.01_vphysc.nc")
    vphysc = Dataset(file_physc)

    # start calculation
    cmr2ram = np.exp(1.5 * (np.log(sigma)) ** 2)

    air_dens = vphysc.variables['rhoam1'][:, :, :, :].squeeze()
    print('Dens: ', air_dens.min(), air_dens.max())
    airmass = vphysc.variables['grmassm1'][:, :, :, :].squeeze()
    print('Air mass: ', airmass.min(), airmass.max())
    area = tracer.variables['gboxarea'][:, :, :].squeeze()
    print('Grid area: ', area.min(), area.max())

    CCN = np.zeros((nSat, len(time), len(lat), len(lon)))
    CCN_flux = np.zeros((nSat, len(time), len(lat), len(lon)))


    for iMode in range(3):
        print('iMode = ', iMode)
        N_tot = tracer.variables['NUM_' + mode[iMode]][:, :, :, :].squeeze() * airmass
        N_tot = np.where(N_tot <= 0, 1.e-30, N_tot)
        print('Number: ', (N_tot * air_dens / airmass / 1e06)[:, -1, :, :].max(),
              (N_tot * air_dens / airmass / 1e06)[:, -1, :, :].min())

        M_su = tracer.variables['SO4_' + mode[iMode]][:, :, :, :].squeeze() * airmass
        M_su = np.where(M_su <= 0, 0, M_su)
        M_oc = tracer.variables['OC_' + mode[iMode]][:, :, :, :].squeeze() * airmass
        M_oc = np.where(M_oc <= 0, 0, M_oc)
        M_bc = tracer.variables['BC_' + mode[iMode]][:, :, :, :].squeeze() * airmass
        M_bc = np.where(M_bc <= 0, 0, M_bc)

        if iMode == 0:
            M_ss = 0
            M_du = 0
            M_moa = 0
        else:
            M_ss = tracer.variables['SS_' + mode[iMode]][:, :, :, :].squeeze() * airmass
            M_ss = np.where(M_ss <= 0, 0, M_ss)
            M_moa = (tracer.variables['POL_' + mode[iMode]][:, :, :, :].squeeze() +
                     tracer.variables['LIP_' + mode[iMode]][:, :, :, :].squeeze() +
                     tracer.variables['PRO_' + mode[iMode]][:, :, :, :].squeeze()) * airmass
            M_moa = np.where(M_moa <= 0, 0, M_moa)
            M_du = tracer.variables['DU_' + mode[iMode]][:, :, :, :].squeeze() * airmass
            M_du = np.where(M_du <= 0, 0, M_du)


        if ((iMode == 1) or (iMode == 2)):
            Vol = (M_ss / Rho_ss + M_su / Rho_su + M_oc / Rho_oc + M_bc / Rho_bc + M_du / Rho_du + M_moa / Rho_moa)
            Kappa = (Kap_ss * M_ss / Rho_ss + Kap_su * M_su / Rho_su + Kap_oc * M_oc / Rho_oc +
                     Kap_bc * M_bc / Rho_bc + Kap_du * M_du / Rho_du + Kap_moa * M_moa / Rho_moa) / Vol
        else:
            Vol = (M_su / Rho_su + M_oc / Rho_oc + M_bc / Rho_bc + M_ss / Rho_ss + M_du / Rho_du + M_moa / Rho_moa)
            Kappa = (Kap_su * M_su / Rho_su + Kap_oc * M_oc / Rho_oc + Kap_bc * M_bc / Rho_bc +
                     Kap_ss * M_ss / Rho_ss + Kap_du * M_du / Rho_du + Kap_moa * M_moa / Rho_moa) / Vol

        cmr = (Vol / N_tot * 0.75 / np.pi) ** (1. / 3.) / cmr2ram[iMode]
        cmr = np.where(N_tot == 1.e-30, 1e-30, cmr)
        print('cmr: ', cmr[:, -1, :, :].max(), cmr[:, -1, :, :].min(), np.median(cmr[:, -1, :, :]))

        Kappa = np.where(Kappa > 0.04, Kappa, 0.04)

        A = 2.0 * MolWeight_water * SurfTen / Rgas / Rho_water / Temp

        rc = np.zeros((len(time), len(lev), len(lat), len(lon)))
        for iSat in range(nSat):
            for iz in range(len(lev)):
                rc[:, iz, :, :] = A[:, iz, :, :] / 3.0 * (2.0 / Smax[iSat] / np.sqrt(Kappa[:, iz, :, :])) ** (2.0 / 3.0)
            print('rc: ', rc[:, -1, :, :].min(), rc[:, -1, :, :].max())

            N_act = N_tot * 0.5 * erfc(np.log(rc / cmr) / np.sqrt(2) / np.log(sigma[iMode]))
            N_act = np.where(N_tot <= 1.e-30, 0, N_act)

            CCN[iSat, :, :, :] = CCN[iSat, :, :, :] + np.sum(N_act, axis=1) / area
            v_850 = v_wind[:, idx_850, :, :]

            CCN_flux[iSat, :, :, :] = v_850 * CCN[iSat, :, :, :]


            print('N_act:', (N_act * air_dens / airmass / 1e06)[:, -1, :, :].max())
            print(Smax[iSat], CCN[iSat, :, :, :].max())

    output_dir = './CCN/'
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, f'ac3_arctic_{date}_ccn_burden_flux.nc')

    with Dataset(output_file, 'w', format='NETCDF4') as nc_out:
        nc_out.createDimension('time', len(time))
        nc_out.createDimension('lat', len(lat))
        nc_out.createDimension('lon', len(lon))
        nc_out.createDimension('smax', nSat)

        time_var = nc_out.createVariable('time', 'f4', ('time',))
        lat_var = nc_out.createVariable('lat', 'f4', ('lat',))
        lon_var = nc_out.createVariable('lon', 'f4', ('lon',))
        smax_var = nc_out.createVariable('smax', 'f4', ('smax',))

        time_var[:] = time
        lat_var[:] = lat
        lon_var[:] = lon
        smax_var[:] = Smax

        time_var.units = ncdfdataset.variables['time'].units
        lat_var.units = 'degrees_north'
        lon_var.units = 'degrees_east'
        smax_var.units = 'fraction'
        smax_var.long_name = 'Supersaturation'

        ccn_var = nc_out.createVariable('CCN_burden', 'f4', ('smax', 'time', 'lat', 'lon'), zlib=True)
        ccn_var.units = 'm-2'
        ccn_var.long_name = 'Cloud Condensation Nuclei burden'
        ccn_var[:] = CCN

        flux_var = nc_out.createVariable('CCN_meridional_flux', 'f4', ('smax', 'time', 'lat', 'lon'), zlib=True)
        flux_var.units = 'm-1 s-1'
        flux_var.long_name = 'Meridional CCN flux at 850 hPa'
        flux_var[:] = CCN_flux

    print(f"Saved CCN and flux to {output_file}")
