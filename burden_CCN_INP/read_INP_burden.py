from utils_functions import utils
from utils_functions.map_plots import *


if __name__=='__main__':
    data_list = []
    path = '/work/bb1005/b383238/INP/Marine/'

    month_names = ['February','September']

    path_inp_burden = '/work/bb1005/b383238/INP/'
    path_inp_burden = '/work/bb1005/b381361/echam_postproc/cloud_analysis_plots/immersed_droplets/INP/'
    gboxarea = xr.open_mfdataset('/work/bb1178/b324073/ac3_arctic/ac3_arctic_199005.01_emi.nc',
                                  concat_dim="time", combine='nested')
    #read data
    gboxarea_m = gboxarea['gboxarea'].mean(dim='time', skipna=True)
    gboxarea_60 = gboxarea_m.where(gboxarea_m.lat>60, drop=True)
    moa = xr.open_mfdataset(path_inp_burden + 'Marine/ac3_arctic_*_inp_marine_burden_850hPa_flux.nc',
                            concat_dim="time", combine='nested')
    dust = xr.open_mfdataset(path_inp_burden + 'Dust/ac3_arctic_*_inp_dust_850hPa_burden_flux.nc',
                            concat_dim="time", combine='nested')

    moa_m = moa.groupby('time.month').mean().assign_coords(lat=gboxarea.lat)
    dust_m = dust.groupby('time.month').mean().assign_coords(lat=gboxarea.lat)
    moa_m_lat = moa_m.INP_burden.mean(dim='lon', skipna=True)
    dust_m_lat = dust_m.INP_burden.mean(dim='lon', skipna=True)

    moa_mean = moa.mean(dim='time', skipna=True)
    dust_mean = dust.mean(dim='time', skipna=True)

    # Plot global maps of average marine and dust INP burden
    plot_global_inp_marine_dust(moa_mean, dust_mean)
    # plot_global_ccn_marine_marine(moa_mean, dust_mean)

    # Extract seasons
    moa_early_winter = utils.sel_season(moa, [10, 12])
    moa_late_winter = utils.sel_season(moa, [1, 3])
    moa_early_summer = utils.sel_season(moa, [4, 6])
    moa_summer = utils.sel_season(moa, [7, 9])
    dust_early_winter = utils.sel_season(dust, [10, 12])
    dust_late_winter = utils.sel_season(dust, [1, 3])
    dust_early_summer = utils.sel_season(dust, [4, 6])
    dust_summer = utils.sel_season(dust, [7, 9])

    # Extract Arctic values also per seasons
    list_moa_seasons_60_m = []
    list_dust_seasons_60_m = []
    list_moa_seasons = [moa_early_winter, moa_late_winter, moa_early_summer, moa_summer]
    list_dust_seasons = [dust_early_winter, dust_late_winter, dust_early_summer, dust_summer]

    for s, d in zip(list_moa_seasons, list_dust_seasons):
        s_60 = s.where(s.lat>60, drop=True).mean(dim='time', skipna=True)
        list_moa_seasons_60_m.append(s_60)

        d_60 = d.where(d.lat>60, drop=True).mean(dim='time', skipna=True)
        list_dust_seasons_60_m.append(d_60)

    # plot_arctic_inp_marine_dust_new_colors(list_moa_seasons_60_m)
    plot_arctic_inp_marine_dust(list_moa_seasons_60_m, 'pcho')
    plot_arctic_inp_marine_dust(list_dust_seasons_60_m, 'dust')

    list_moa_dust = [list_moa_seasons_60_m[2], list_moa_seasons_60_m[3],
                    list_dust_seasons_60_m[2], list_dust_seasons_60_m[3]]

    # Plot Arctic maps of seasonal marine and dust INP burden
    plot_arctic_inp_marine_dust_new_colors(list_moa_dust)




