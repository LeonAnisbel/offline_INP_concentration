import xarray as xr
import dask
from plot_vert_cross_section import *
from utils_functions.utils import *

if __name__=='__main__':
    dask.config.set({'array.slicing.split_large_chunks': True})

    data_list = []
    path = '/work/bb1005/b381361/echam_postproc/transform_echam_lev/immersed_droplets/'
    all_lats = True

    month_names = ['February','September']

    #Read data
    moa = xr.open_mfdataset(path+'pmoa/ac3_arctic_*_pmoa_immerse_plev.nc',
                            concat_dim="time", combine='nested')
    dust = xr.open_mfdataset(path+'dust/ac3_arctic_*_du_immerse_plev.nc',
                           concat_dim="time", combine='nested')
    temp_K = xr.open_mfdataset(path+'temperature/ac3_arctic_*_temperature_plev.nc',
                             concat_dim="time",combine='nested')
    temp = temp_K-273.15

    # Extract seasons
    moa_winter = sel_season(moa, [1,3], all_lats=all_lats)
    moa_summer = sel_season(moa, [7,9], all_lats=all_lats)
    dust_winter = sel_season(dust, [1,3], all_lats=all_lats)
    dust_summer = sel_season(dust, [7,9], all_lats=all_lats)
    temp_winter = sel_season(temp, [1,3], all_lats=all_lats)
    temp_summer = sel_season(temp, [7,9], all_lats=all_lats)

    # Compute seasonal mean
    temp_winter_m = zonal_time_mean(temp_winter)
    temp_summer_m = zonal_time_mean(temp_summer)
    moa_winter_m = zonal_time_mean(moa_winter)
    moa_summer_m = zonal_time_mean(moa_summer)
    dust_winter_m = zonal_time_mean(dust_winter)
    dust_summer_m = zonal_time_mean(dust_summer)

    #Compute and plot seasonal zonal as a difference between 1990-2004 and 2005-2019
    call_plot_function_diff(moa_winter, moa_summer,
                            dust_winter, dust_summer,
                            temp_winter_m, temp_summer_m,
                            all_lats=all_lats)

    # Plot zonal mean and MOA/DUST ratio per season averaged over the 30-year period.
    call_plot_functions(moa_winter_m, moa_summer_m,
                           dust_winter_m, dust_summer_m,
                           temp_winter_m, temp_summer_m,
                        all_lats=all_lats)

### Plot immersed droplet at -10 and -25 interpolated temperatures (requires verification!!!!)
    # data_tot = [data_m_feb,data_m_sep]
    # data_t_tot = [T_feb,T_sep]
    #
    # ratio_10 = []
    # ratio_25 = []
    # height_10 = []
    # height_25 = []

    # for mo in range(2):
    #     d_m = data_tot[mo].mean(dim = 'lon')
    #     d_m_moa =
    #     d_m_du = d_m['ndusol_strat_a']+ d_m['ndusol_strat_c']
    #     Temp = data_t_tot[mo]
    #
    #     from scipy import interpolate
    #     idx_height_10 = []
    #     idx_height_25 = []
    #     idx_du_moa_rate_10 = []
    #     idx_du_moa_rate_25 = []
    #
    #     for i in range(len(T_sep.lat)):
    #         Temp_lat = Temp.isel(lat=i)
    #         d_m_moa_lat = d_m_moa.isel(lat=i)
    #         d_m_du_lat = d_m_du.isel(lat=i)
    #
    #
    #         f = interpolate.interp1d(Temp_lat[20:],Temp.height[20:],fill_value="extrapolate")
    #         idx_10 = f(-12.0)
    #         idx_25 = f(-25.0)
    #
    #         if idx_10 < 15000 and Temp_lat[20:][-1]>-12:
    #             idx_height_10.append(idx_10/1000)
    #
    #             idx_moa = d_m_moa_lat.interp(height=idx_10)
    #             idx_du = d_m_du_lat.interp(height=idx_10)
    #             idx_du_moa_rate_10.append(np.log(idx_moa/idx_du))
    #
    #         else:
    #             idx = np.nan
    #             idx_height_10.append(idx)
    #
    #             idx_du_moa_rate_10.append(idx)
    #
    #         if idx_25 < 20000  and Temp_lat[20:][-1]>-25 :
    #             idx_height_25.append(idx_25/1000)
    #
    #             idx_du = d_m_du_lat.interp(height=idx_25)
    #             idx_moa = d_m_moa_lat.interp(height=idx_25)
    #             idx_du_moa_rate_25.append(np.log(idx_moa/idx_du))
    #         else:
    #             idx = np.nan
    #             idx_height_25.append(idx)
    #
    #             idx_du_moa_rate_25.append(idx)
    #
    #     ratio_10.append(idx_du_moa_rate_10)
    #     ratio_25.append(idx_du_moa_rate_25)
    #     height_10.append(idx_height_10)
    #     height_25.append(idx_height_25)
    #
    # label_10 = '$-12 {^oC}$ isotherm height '
    # title_10 = 'Ratio MOA to Dust immersed in droplets for $-12 {^oC}$'
    # zonal_isotherm(Temp,ratio_10,height_10,title_10,label_10,out_dir)
    #
    # label_25 = '$-25 {^oC}$ isotherm height '
    # title_25 = 'Ratio MOA to Dust immersed in droplets for $-25 {^oC}$'
    # zonal_isotherm(Temp,ratio_25,height_25,title_25,label_25,out_dir)
