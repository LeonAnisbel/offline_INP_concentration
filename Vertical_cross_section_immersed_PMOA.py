import xarray as xr
import dask
from plot_vert_cross_section import *

if __name__=='__main__':
    data_list = []
    path = '/work/bb1005/b381361/echam_postproc/transform_echam_lev/immersed_droplets/'

    month_names = ['February','September']

    moa = xr.open_mfdataset('pmoa/ac3_arctic_*_pmoa_immerse_plev.nc',
                            concat_dim="time", combine='nested')
    dust = xr.open_mfdataset('dust/ac3_arctic_*_du_immerse_plev.nc',
                           concat_dim="time", combine='nested')
    temp = xr.open_mfdataset('temperature/ac3_arctic_*_temperature_plev.nc',
                             concat_dim="time",combine='nested')

    moa_mean = moa.pmoa_immerse.mean(dim=['time', 'lon'])
    print(moa_mean)
    dust_mean = dust.du_immerse.mean(dim=['time', 'lon'])
    temp_mean = temp.temperature.mean(dim=['time', 'lon'])-273.16

    data_feb = moa_mean
        # xr.open_mfdataset('*_02_ham_t63.nc', concat_dim="time",combine='nested'))
    data_t_feb = temp_mean

        # xr.open_mfdataset('*_02_atm_t63.nc', concat_dim="time",combine='nested'))

    data_sep = moa_mean
        # xr.open_mfdataset('*_02_ham_t63.nc', concat_dim="time",combine='nested'))
    data_t_sep = temp_mean
        # xr.open_mfdataset('*_02_atm_t63.nc', concat_dim="time",combine='nested'))

    # data_sep = xr.open_mfdataset(path+'*_09_ham_t63.nc', concat_dim="time",combine='nested')
    # data_t_sep = xr.open_mfdataset(path+'*_09_atm_t63.nc', concat_dim="time",combine='nested')


    title = 'Vertical cross sections of the ratio of MOA to Dust particles immersed in droplets'
    clevs = [ -5,-4,-3,-2,-1, 0, 1, 2, 3, 4,5]
    color = ['#104dff','#3f72ff','#7098ff','#9fb8ff','#cfdcff','#ffc5c7','#fe9497','#fe7b81','#fe1e34','#980a0f']
    vmi,vma = -5, 5
    unit = 'log (MOA/Dust)'
    factor = 1e-6
    Cnf = [title,clevs,color,vmi,vma,unit,factor]
    zonal_mean_FF_MOA_DUST(moa_mean, moa_mean, dust_mean, dust_mean,
                           temp_mean, temp_mean,'',Cnf)


    title = 'Zonal mean particles immersed in droplets '
    clevs = [ 1e-8,1e-7,1e-6,1e-5,1e-4, 1e-3, 1e-2, 1e-1, 1, 1e1, 1e2]
    color = ['#0f00d2','#0330ff','#0299ff','#10fde5','#65fe91','#b6ff40','#ffdd03','#ff7e03','#ff2304','#9b0102']
    vmi,vma = 1e-8, 1e2
    unit = 'N$_{imm}$ (cm$^{-3}$)'
    factor = 1e-6
    Cnf = [title,clevs,color,vmi,vma,unit,factor]
    zonal_mean_FF(moa_mean, moa_mean, dust_mean, dust_mean,
                           temp_mean, temp_mean,'',Cnf)


### Plot immersed droplet at -10 and -25 interpolated temperatures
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
