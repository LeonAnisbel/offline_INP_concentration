import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.ticker import FuncFormatter
from matplotlib.colors import TwoSlopeNorm
import matplotlib.ticker as ticker
from utils_functions.utils import fifteen_yr_mean, zonal_time_mean


def zonal_mean_FF(moa_1,moa_2, dust_1, dust_2, temp_1,temp_2, ID, Cnf, fig_size):
    """
    This function creates the plots of zonal mean of the MOA and DUST immersed in cloud droplets
    with values averaged per season over the 30-year period.
    :return: None
    """
    font = 22
    title,clevs,color,vmi,vma,unit,f = Cnf[0],Cnf[1],Cnf[2],Cnf[3],Cnf[4],Cnf[5],Cnf[6]

    fig, axes = plt.subplots(2, 2,figsize=(fig_size[0],fig_size[1]))
    axs = axes.flatten()
    print(axs)
    # fig.subplots_adjust(hspace=0.1)

    # fig.suptitle(title+ ID, fontsize=18)

    cmap1 = mcolors.ListedColormap(color)
    norm1 = mcolors.BoundaryNorm(clevs, cmap1.N, extend = 'neither')
    m = axs[0].contourf(moa_1.lat, moa_1.plev/100, moa_1*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[0].contour(temp_1.lat, temp_1.plev/100, temp_1,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[0].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[0].set_title('PMOA \n (January-February-March)', fontsize=font)
    axs[0].invert_yaxis()


    m = axs[1].contourf(moa_2.lat, moa_2.plev/100, moa_2*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[1].contour(temp_2.lat, temp_2.plev/100, temp_2,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[1].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2 )
    axs[1].invert_yaxis()
    axs[1].set_title('PMOA \n (July-August-September)', fontsize=font)



    m = axs[2].contourf(dust_1.lat, dust_1.plev/100, dust_1*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[2].contour(temp_1.lat, temp_1.plev/100, temp_1,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[2].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[2].invert_yaxis()
    axs[2].set_title('\n Dust \n (January-February-March)', fontsize=font)



    m = axs[3].contourf(dust_2.lat, dust_2.plev/100,dust_2*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[3].contour(temp_2.lat, temp_2.plev/100,temp_2,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[3].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2 )
    axs[3].invert_yaxis()
    axs[3].set_title('\n Dust \n (July-August-September)', fontsize=font)

    fmt = lambda clevs, pos: '{:.1e}'.format(clevs)

    cbar = fig.colorbar(m, ax = axs,
                        orientation = 'horizontal',
                        ticks = clevs,format=FuncFormatter(fmt),
                        shrink = 1, pad = 0.15,fraction=0.15,aspect = 40)
    cbar.ax.tick_params(labelsize=font, labelrotation=0)
    cbar.ax.set_title(unit,fontsize=font+2)

    axs[0].set_xlabel(' ', fontsize=font)
    axs[1].set_xlabel(' ', fontsize=font)

    for ax in axs.flat:
        ax.set_xlabel('Latitud $({^0})$', fontsize=font)
        ax.set_ylabel('Pressure (hPa)', fontsize=font)
        ax.set_ylim(1000,200)
        ax.tick_params(axis="x", labelsize=font)
        ax.tick_params(axis="y", labelsize=font)

    for ax in axs.flat:
        ax.label_outer()
    plt.savefig('./plots/'+title + '.png',dpi = 300)
    plt.close()


## Function to plot ratio
def zonal_mean_FF_MOA_DUST(moa_1,moa_2, dust_1, dust_2, temp_1,temp_2, ID, Cnf_ratio,fig_size):
    """
    This function creates the plots of zonal mean of the MOA/DUST ratio of particles immersed in cloud droplets
     with values averaged per season over the 30-year period.
    :return: None
    """
    title, clevs, color, vmi, vma, unit, f = (Cnf_ratio[0], Cnf_ratio[1], Cnf_ratio[2], Cnf_ratio[3],
                                              Cnf_ratio[4], Cnf_ratio[5], Cnf_ratio[6])

    fig, axs = plt.subplots(1, 2, figsize=(fig_size[0], fig_size[1]))
    # fig.suptitle(title + ID, fontsize=18)

    cmap1 = mcolors.ListedColormap(color)
    norm1 = mcolors.BoundaryNorm(clevs, cmap1.N, extend='neither')
    ratio1 = np.where(dust_1 > 0, moa_1/dust_1, 1)
    m = axs[0].contourf(moa_1.lat, moa_1.plev/100, np.log(ratio1) , vmin=vmi, vmax=vma,
                        levels=clevs, colors=color)
    CS = axs[0].contour(temp_1.lat, temp_1.plev/100, temp_1, colors=('k',),
                        levels=[-35, -20, -10, 0], linewidths=(1,), )
    axs[0].clabel(CS, fmt='%2.f', colors='k', fontsize=14)
    axs[0].set_title('N$_{imm}$ PMOA/Dust \n (January-February-March)', fontsize=18)
    axs[0].invert_yaxis()

    ratio2 = np.where(dust_2 > 0, moa_2/dust_2, 1)
    m = axs[1].contourf(moa_2.lat, moa_2.plev/100, np.log(ratio2) , vmin=vmi, vmax=vma,
                        levels=clevs, colors=color)
    CS = axs[1].contour(temp_2.lat, temp_2.plev/100, temp_2, colors=('k',),
                        levels=[-35, -20, -10, 0], linewidths=(1,), )
    axs[1].clabel(CS, fmt='%2.f', colors='k', fontsize=14)
    axs[1].set_title('N$_{imm}$ PMOA/Dust \n (July-August-September)', fontsize=18)
    axs[1].invert_yaxis()

    cbar = fig.colorbar(m, ax=axs,
                        orientation='horizontal',
                        ticks=clevs, extend = 'both',
                        shrink=1, pad=0.15, fraction=0.15, aspect=40)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.ax.set_title(unit, fontsize=18)

    font = 20
    for ax in axs.flat:
        ax.set_xlabel('Latitud $({^0})$', fontsize=font)
        ax.set_ylabel('Pressure (hPa)', fontsize=font)
        ax.set_ylim(1000,200)
        ax.tick_params(axis="x", labelsize=font)
        ax.tick_params(axis="y", labelsize=font)

    for ax in axs.flat:
        ax.label_outer()

    plt.savefig('plots/'+title +'_plev.png', dpi=300)
    plt.close()


def set_colorbar(axs, m, unit, levels):
    """Creates, add and customize the colorbar
    :return: None
    """
    cbar = plt.colorbar(m, ax=axs,
                        orientation='horizontal',
                         extend = 'both',
                        shrink=1, pad=0.15,
                        fraction=0.15, aspect=20,
                        ticks=levels  )
    cbar.locator = ticker.MaxNLocator(nbins=7, prune=None)
    cbar.update_ticks()
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.set_label(unit, fontsize=18)


## Function to plot ratio
def difference_zonal_mean_FF_MOA_DUST(moa_1,moa_2, dust_1, dust_2, temp_1,temp_2, ID, Cnf_ratio, fig_size):
    """ Plotting function of zonal mean of immersed MOA and DUST particles in cloud droplets as well as PMOA/Dust ratio
     as the difference between 1990-2004 and 2005-2019 (set up only for summer but can be easily adapted)
     :return: None
     """
    title, clevs, color, vmi, vma, unit, f = (Cnf_ratio[0], Cnf_ratio[1], Cnf_ratio[2], Cnf_ratio[3],
                                              Cnf_ratio[4], Cnf_ratio[5], Cnf_ratio[6])
    font = 18
    fig, axs = plt.subplots(2, 2, figsize=(fig_size[0], fig_size[1]))
    axs = axs.flatten()
    # fig.suptitle(title + ID, fontsize=18)

    levels = np.arange(-0.9, 0.9 + 0.3, 0.3)
    norm = TwoSlopeNorm(vmin=-0.9, vcenter=0., vmax=0.9)
    perc_inc_moa = moa_2[1]-moa_2[0]#period 2005-2019 minus 1990-2004
    perc_inc_dust = dust_2[1]-dust_2[0]#period 2005-2019 minus 1990-2004
    ratio_2_1 = np.where(dust_2[0]>0, moa_2[0]/dust_2[0], 0)
    ratio_2_2 = np.where(dust_2[1]>0, moa_2[1]/dust_2[1], 0)
    ratio_2_perc_inc = (ratio_2_2-ratio_2_1)

    m = axs[0].contourf(perc_inc_moa.lat, perc_inc_moa.plev/100,
                        perc_inc_moa*f,
                        levels=levels,
                        norm=norm,
                        cmap='bwr',
                        extend='both')
    #, vmin=vmi, vmax=vma,levels=clevs, colors=color
    CS = axs[0].contour(temp_2.lat, temp_2.plev/100,
                        temp_2, colors=('k',),
                        levels=[-35, -20, -10, 0],
                        linewidths=(1,), )
    axs[0].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[0].set_title('N$_{imm}$ PMOA', fontsize=font)
    set_colorbar(axs[0], m, 'cm$^{-3}$', levels)

    m = axs[1].contourf(perc_inc_dust.lat, perc_inc_dust.plev/100,
                        perc_inc_dust*f,
                        levels=levels,
                        norm=norm,
                        extend='both',
                        cmap='bwr')
    #, vmin=vmi, vmax=vma,levels=clevs, colors=color
    CS = axs[1].contour(temp_2.lat, temp_2.plev/100,
                        temp_2, colors=('k',),
                        levels=[-35, -20, -10, 0],
                        linewidths=(1,), )
    axs[1].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[1].set_title('N$_{imm}$ Dust', fontsize=font)
    set_colorbar(axs[1], m, 'cm$^{-3}$', levels)

    levels = np.arange(-1.5, 1.5 + 0.5, 0.5)
    norm = TwoSlopeNorm(vmin=-1.5, vcenter=0.0, vmax=1.5)
    m = axs[2].contourf(perc_inc_moa.lat,perc_inc_moa.plev/100,
                        ratio_2_perc_inc,
                        levels=levels,
                        norm=norm,
                        extend='both',
                        cmap='bwr')
    CS = axs[2].contour(temp_2.lat, temp_2.plev/100, temp_2, colors=('k',),
                        levels=[-35, -20, -10, 0], linewidths=(1,), )
    axs[2].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[2].set_title('N$_{imm}$ PMOA/Dust', fontsize=font)
    set_colorbar(axs[2], m, ' ', levels)

    axs[3].axis('off')


    for ax in axs:
        ax.invert_yaxis()
        ax.set_xlabel('Latitud $({^0})$', fontsize=font)
        ax.set_ylabel('Pressure (hPa)', fontsize=font)

        ax.set_ylim(1000,200)
        # ax.set_xlim(-90,90)

        # ax.tick_params(axis="x", labelsize=font)
        ax.tick_params(axis="y", labelsize=font)

    for ax in axs:
        ax.label_outer()

    fig.tight_layout()
    plt.savefig('plots/'+ title + '_JAS_plev.png', dpi=300)
    plt.close()



# def zonal_isotherm(Temp,rate,height,title,lab,out_dir):
#
#     fig = plt.figure()
#     ax = fig.add_subplot(111)
#     ax.plot(Temp.lat,rate[0],'bo', label = 'January-February-March')
#     ax.plot(Temp.lat,rate[1],'ro', label = 'July-August-September')
#
#     ax.legend(loc=0)
#     ax.set_ylim(-3,3)
#     ax.grid()
#     ax.set_xlabel('Latitud (${^o}$)')
#     ax.set_ylabel('$N_{imm}$ $log(\dfrac{MOA}{Dust})$')
#     #
#     ax2 = ax.twinx()
#     ax2.plot(Temp.lat,height[0],'b--', label = lab +  'January-February-March')
#     ax2.plot(Temp.lat,height[1],'r--', label = lab +  'July-August-September')
#     ax2.set_ylabel('Height (km)')
#     ax2.set_ylim(0, 10)
#     ax2.legend(loc=2)
#
#     zero = len(rate[0]) * [0]
#     ax.plot(Temp.lat,zero,'k-')
#
#     plt.title(title)
#
#     plt.savefig('plots/' + lab +'.png')


def call_plot_functions(moa_winter_m, moa_summer_m,
                           dust_winter_m, dust_summer_m,
                           temp_winter_m, temp_summer_m,
                        all_lats=True):
    """
    This function declares the parameters to customize the plots and calls the plotting function of zonal mean of
    immersed MOA and DUST particles in cloud droplets and the MOA/DUST ratio per season for the 30-year period.
    :var moa_winter_m:  average seasonal MOA immersed in cloud droplets  (winter)
    :var moa_summer_m: average seasonal MOA immersed in cloud droplets  (summer)
    :var dust_winter_m:  average seasonal Dust immersed in cloud droplets  (winter)
    :var dust_summer_m: average seasonal Dust immersed in cloud droplets  (summer)
    :var temp_winter_m: average seasonal temperature (winter)
    :var temp_summer_m: average seasonal temperature (summer)
    :param all_lats: determines the Fig parameters for a vertical-cross-section over all latitudes (True) or only for
    the Northern Hemisphere (False)
    :return: None
    """
    title1 = 'Zonal_mean_cross_sections_ratio_MOA_Dust_particles_immersed_in_droplets'
    title2 = 'Zonal_mean_particles_immersed_in_droplets'
    fig_size1 = [20,8]
    fig_size2 = [20,18]

    if not all_lats:
        title1 = title1 + '_North_hemisphere'
        title2 = title2 + '_North_hemisphere'
        fig_size1 = [14,8]
        fig_size2 = [20,18]

    clevs = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
    color = ['#104dff', '#3f72ff', '#7098ff', '#9fb8ff', '#cfdcff', '#ffc5c7', '#fe9497', '#fe7b81', '#fe1e34',
             '#980a0f']
    vmi, vma = -5, 5
    unit = 'log (PMOA/Dust)'
    factor = 1e-6
    Cnf = [title1, clevs, color, vmi, vma, unit, factor]
    zonal_mean_FF_MOA_DUST(moa_winter_m.pmoa_immerse, moa_summer_m.pmoa_immerse,
                           dust_winter_m.du_immerse, dust_summer_m.du_immerse,
                           temp_winter_m.temperature, temp_summer_m.temperature,
                           '', Cnf, fig_size1)


    clevs2 = [1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 1e1, 1e2]
    color2 = ['#0f00d2', '#0330ff', '#0299ff', '#10fde5', '#65fe91', '#b6ff40', '#ffdd03', '#ff7e03', '#ff2304',
              '#9b0102']
    vmi2, vma2 = 1e-8, 1e2
    unit2 = 'N$_{imm}$ (cm$^{-3}$)'
    factor2 = 1e-6
    Cnf2 = [title2, clevs2, color2, vmi2, vma2, unit2, factor2]
    zonal_mean_FF(moa_winter_m.pmoa_immerse, moa_summer_m.pmoa_immerse,
                  dust_winter_m.du_immerse, dust_summer_m.du_immerse,
                  temp_winter_m.temperature, temp_summer_m.temperature,
                  '', Cnf2, fig_size2)


def call_plot_function_diff(moa_winter, moa_summer,
                            dust_winter, dust_summer,
                            temp_winter_m, temp_summer_m,
                            all_lats=True):
    """
    This function computes the seasonal 15-year mean of moa and dust. Declares the parameters to customize the plots
    and calls the plotting function of zonal mean of immersed MOA and DUST particles in cloud droplets as the
    difference between 1990-2004 and 2005-2019
    :var moa_winter:  average seasonal MOA immersed in cloud droplets  (winter)
    :var moa_summer: average seasonal MOA immersed in cloud droplets  (summer)
    :var dust_winter:  average seasonal Dust immersed in cloud droplets  (winter)
    :var dust_summer: average seasonal Dust immersed in cloud droplets  (summer)
    :var temp_winter_m: average seasonal temperature (winter)
    :var temp_summer_m: average seasonal temperature (summer)
    :var all_lats: determines the Fig parameters for a vertical-cross-section over all latitudes (True) or only for the Northern Hemisphere (False)
    :return: None
    """
    title = 'Zonal_mean_cross_sections_difference_ratio_PMOA_Dust_particles_immersed_in_droplets_for_1990-2004_to_2005-2019'
    fig_size = [18,16]
    if not all_lats:
        title = title+ '_North_hemisphere'
        fig_size = [16, 16]
    clevs = [ -5,-4,-3,-2,-1, 0, 1, 2, 3, 4,5]
    color = ['#104dff','#3f72ff','#7098ff','#9fb8ff','#cfdcff','#ffc5c7','#fe9497','#fe7b81','#fe1e34','#980a0f']
    vmi,vma = -5, 5
    factor = 1e-6
    unit = ' '
    Cnf = [title,clevs,color,vmi,vma,unit,factor]

    # compute temporal means for 15-year periods
    moa_winter_period_mean = []
    for period in (fifteen_yr_mean(moa_winter)):
        # compute zonal mean
        moa_winter_period_mean.append(zonal_time_mean(period.pmoa_immerse))

    moa_summer_period_mean = []
    for period in (fifteen_yr_mean(moa_summer)):
        moa_summer_period_mean.append(zonal_time_mean(period.pmoa_immerse))

    dust_winter_period_mean = []
    for period in (fifteen_yr_mean(dust_winter)):
        dust_winter_period_mean.append(zonal_time_mean(period.du_immerse))

    dust_summer_period_mean = []
    for period in (fifteen_yr_mean(dust_summer)):
        dust_summer_period_mean.append(zonal_time_mean(period.du_immerse))

    difference_zonal_mean_FF_MOA_DUST(moa_winter_period_mean, moa_summer_period_mean,
                                   dust_winter_period_mean, dust_summer_period_mean,
                                   temp_winter_m.temperature, temp_summer_m.temperature,
                                   '',Cnf, fig_size)