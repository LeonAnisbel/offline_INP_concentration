from utils_functions import utils
from utils_functions.map_plots import *


if __name__=='__main__':
    path_ccn_burden = '/work/bb1005/b381361/echam_postproc/cloud_analysis_plots/immersed_droplets/CCN/'
    gboxarea = xr.open_mfdataset('/work/bb1178/b324073/ac3_arctic/ac3_arctic_199005.01_emi.nc',
                                  concat_dim="time", combine='nested')

    #read data
    gboxarea_m = gboxarea['gboxarea'].mean(dim='time', skipna=True)
    gboxarea_60 = gboxarea_m.where(gboxarea_m.lat>60, drop=True)

    spmoaoff = xr.open_mfdataset(path_ccn_burden + 'echam_base_*_ccn_burden_flux.nc',
                            concat_dim="time", combine='nested')
    spmoaon = xr.open_mfdataset(path_ccn_burden + 'ac3_arctic_*_ccn_burden_flux.nc',
                            concat_dim="time", combine='nested')


    spmoaoff_mean = spmoaoff.mean(dim='time', skipna=True)
    spmoaon_mean = spmoaon.mean(dim='time', skipna=True)
    vm_list = [[1e10, 1e12], [1e11,1e13], [1e11,1e13], [1e12,1e13], [1e12,1e13]]
    for i,s in enumerate(spmoaon.smax.values):
        spmoaoff_mean_s = spmoaoff_mean.isel(smax = i)
        spmoaon_mean_s = spmoaon_mean.isel(smax = i)
        print(spmoaoff_mean_s.CCN_burden.max().values)
        ss = round(s,4)
        # Plot global maps of temporally averaged CCN for each supersaturation
        plot_global_ccn(spmoaoff_mean_s,
                          spmoaon_mean_s,
                          ss,
                          vm_list[i])

    # Extract seasons for the Arctic
    spmoaoff_winter = utils.sel_season(spmoaoff, [1, 3])
    spmoaoff_summer = utils.sel_season(spmoaoff, [7, 9])
    spmoaoff_winter_m = (spmoaoff_winter.where(spmoaoff_winter.lat > 60, drop=True).
                              mean(dim='time', skipna=True))
    spmoaoff_summer_m = (spmoaoff_summer.where(spmoaoff_summer.lat > 60, drop=True).
                              mean(dim='time', skipna=True))


    spmoaon_winter = utils.sel_season(spmoaon, [1, 3])
    spmoaon_summer = utils.sel_season(spmoaon, [7, 9])
    spmoaon_winter_m = (spmoaon_winter.where(spmoaon_winter.lat > 60, drop=True).
                              mean(dim='time', skipna=True))
    spmoaon_summer_m = (spmoaon_summer.where(spmoaon_summer.lat > 60, drop=True).
                              mean(dim='time', skipna=True))
    vm_list = [1, 1.5, 2.5, 2.5, 4]

    for i,s in enumerate(spmoaon.smax.values):
        spmoaoff_winter_m_s = spmoaoff_winter_m.isel(smax = i)
        spmoaon_winter_m_s = spmoaon_winter_m.isel(smax = i)
        spmoaoff_summer_m_s = spmoaoff_summer_m.isel(smax = i)
        spmoaon_summer_m_s = spmoaon_summer_m.isel(smax = i)
        print(spmoaoff_winter_m_s.CCN_burden.max().values)
        print(spmoaoff_summer_m_s.CCN_burden.max().values)

        ss = round(s,4)
        # Plot Arctic maps of seasonal CCN burden
        plot_arctic_ccn(spmoaoff_winter_m_s,
                      spmoaon_winter_m_s,
                      spmoaoff_summer_m_s,
                      spmoaon_summer_m_s,
                      ss,
                      vm_list[i])

    #
    #
    #
    #
    # moa_early_winter = utils.sel_season(moa, [10,12])
    # moa_late_winter = utils.sel_season(moa, [1,3])
    # moa_early_summer = utils.sel_season(moa, [4,6])
    # moa_summer = utils.sel_season(moa, [7,9])
    # dust_early_winter = utils.sel_season(dust, [10,12])
    # dust_late_winter = utils.sel_season(dust, [1,3])
    # dust_early_summer = utils.sel_season(dust, [4,6])
    # dust_summer = utils.sel_season(dust, [7,9])
    #
    #
    # list_moa_seasons_60_m = []
    # list_dust_seasons_60_m = []
    # list_moa_seasons = [moa_early_winter, moa_late_winter, moa_early_summer, moa_summer]
    # list_dust_seasons = [dust_early_winter, dust_late_winter, dust_early_summer, dust_summer]
    #
    # for s, d in zip(list_moa_seasons, list_dust_seasons):
    #     s_60 = s.where(s.lat>60, drop=True).mean(dim='time', skipna=True)
    #     list_moa_seasons_60_m.append(s_60)
    #
    #     d_60 = d.where(d.lat>60, drop=True).mean(dim='time', skipna=True)
    #     list_dust_seasons_60_m.append(d_60)
    #
    # # plot_arctic_inp_marine_dust_new_colors(list_moa_seasons_60_m)
    # plot_arctic_inp_marine_dust(list_moa_seasons_60_m, 'pcho')
    # plot_arctic_inp_marine_dust(list_dust_seasons_60_m, 'dust')
    #
    # list_moa_dust = [list_moa_seasons_60_m[2], list_moa_seasons_60_m[3],
    #                 list_dust_seasons_60_m[2], list_dust_seasons_60_m[3]]
    # plot_arctic_inp_marine_dust_new_colors(list_moa_dust)
    #
    #
    #
    #
