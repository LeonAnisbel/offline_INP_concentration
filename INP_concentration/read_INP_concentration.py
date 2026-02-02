from utils_functions import utils
from utils_functions.map_plots import *


if __name__=='__main__':
    data_list = []
    path = '/work/bb1005/b383238/INP/Marine/'

    month_names = ['February','September']

    path_inp_conc = '/work/bb1005/b383238/INP/'
    path_inp_conc = '/work/bb1005/b381361/echam_postproc/cloud_analysis_plots/immersed_droplets/INP/'
    gboxarea = xr.open_mfdataset('/work/bb1178/b324073/ac3_arctic/ac3_arctic_199005.01_emi.nc',
                                  concat_dim="time", combine='nested')
    fname =  f'Marine/ac3_arctic_*{global_vars.type}_{global_vars.specie_name}_inp_marine_concentration.nc'
    fname2 =  f'Marine/ac3_arctic_*{global_vars.type}_{global_vars.specie_name}_PCHO_SS_ratio.nc'

    #Read data
    gboxarea_m = gboxarea['gboxarea'].mean(dim='time', skipna=True)
    gboxarea_60 = gboxarea_m.where(gboxarea_m.lat>66, drop=True)

    moa = xr.open_mfdataset(path_inp_conc + fname,
                            concat_dim="time", combine='nested')
    moa_m = moa.groupby('time.month').mean().assign_coords(lat=gboxarea.lat)
    moa_mean = moa.sel(temperature=-15.).mean(dim='time', skipna=True)
    plot_global_inp_marine(moa_mean)

    pcho_ss = xr.open_mfdataset(path_inp_conc + fname2,
                            concat_dim="time", combine='nested')
    pcho_ss_late_winter = utils.sel_season(pcho_ss, [10, 12]).mean(dim='time', skipna=True)
    pcho_ss_summer = utils.sel_season(pcho_ss, [7, 9]).mean(dim='time', skipna=True)
    pcho_ss_mean = pcho_ss.mean(dim='time', skipna=True)
    plot_global_pcho_ss_ratio(pcho_ss_late_winter, pcho_ss_summer)

    # Extract seasons
    moa_early_winter = utils.sel_season(moa, [10, 12])
    moa_late_winter = utils.sel_season(moa, [1, 3])
    moa_early_summer = utils.sel_season(moa, [4, 6])
    moa_summer = utils.sel_season(moa, [7, 9])
    list_moa_seasons_60_m = []
    list_moa_seasons = [moa_early_winter, moa_late_winter, moa_early_summer, moa_summer]

    for s in list_moa_seasons:
        s_60 = s.where(s.lat>66, drop=True).mean(dim='time', skipna=True)
        list_moa_seasons_60_m.append(s_60.sel(temperature=-15.))
    # plot_arctic_inp_marine_dust(list_moa_seasons_60_m, 'pcho')
    list_moa = [list_moa_seasons_60_m[2], list_moa_seasons_60_m[3]]
    plot_arctic_inp_marine_new_colors(list_moa)




