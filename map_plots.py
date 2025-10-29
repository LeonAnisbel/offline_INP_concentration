import xarray as xr
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.colors as colors
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.colors import ListedColormap
import cartopy.crs as ccrs
import cartopy
import matplotlib.path as mpath
from cartopy.mpl.gridliner import LATITUDE_FORMATTER
from matplotlib import ticker as mticker
from matplotlib.colors import LogNorm
from xarray.util.generate_aggregations import skipna

import global_vars


def colormap_param():
    """
    Creates colorbar instance
    The code was taken from Hartmann et al. (2025) and modified
    :return: colorbar instance
    """
    # custom colormap
    # col1 = matplotlib.cm.get_cmap('Greys', 128)
    col3 = matplotlib.cm.get_cmap('Greens', 128)
    col2 = matplotlib.cm.get_cmap('Blues', 128)
    col4 = matplotlib.cm.get_cmap('Oranges', 128)
    col5 = LinearSegmentedColormap.from_list('Yellows', [(0, 'lightyellow'), (1, 'gold')], N=128)
    newcolors = np.vstack((
        # col1(np.linspace(0, 0.5, 8)),
                           col2(np.linspace(0.2, 0.8, 8)),
                           col3(np.linspace(0.2, 0.8, 8)),
                           col4(np.linspace(0.1, 0.6, 8)),
                           col5(np.linspace(0.1, 0.6, 8))))

    mymap = ListedColormap(newcolors, name='customMap')
    return mymap

def plot_each_map(ax, data, title, vm, variable, panel_arctic = False):
    """
    Plots the data as subplots
    :var ax:
    :var data: dataset-like data
    :param title: string with subplot title
    :param vm: maximum limit of colorbar scale
    :param variable: string with the name of the variable contained in "data"
    :param panel_arctic: boolean, if True the colorbar will be included
    :return: None
    """
    # if vm[1] > 1e1:
    mymap = colormap_param()
    m = ax.pcolormesh(data.lon, data.lat,
                      data[variable],
                      norm=colors.LogNorm(vmin=vm[0], vmax=vm[1]),
                      cmap=mymap,
                      transform=cartopy.crs.PlateCarree())
    ax.set_title(title, fontsize=14)

    if not panel_arctic:
        cbar = plt.colorbar(m, norm=colors.LogNorm(vmin=1e-03, vmax=1e1), #norm=colors.LogNorm(vmin=1e-3, vmax=1e01)
                            cmap=mymap, extend='max', extendfrac='auto',
                            pad=0.1,
                            shrink=1.0, orientation='horizontal', ax=ax)
        cbar.set_label('m$^{-2}$', fontsize=14)

        cbar.ax.tick_params(labelsize=12)
    else:
        return m

def plot_each_map_new_colors(ax, data, title, vm, cmap1, units, variable):
    """
    Plots the data as subplots and customize the colorbar
    :var ax:
    :var data: dataset-like data
    :param title: string with subplot title
    :param vm: maximum limit of colorbar scale
    :param cmap1: colormap style
    :param units: string with units to display by the colorbar
    :param variable: string with the name of the variable contained in "data"
    :return: None
    """
    m = ax.pcolormesh(data.lon, data.lat,
                      data[variable],
                      cmap=cmap1,
                      vmax = vm,
                      transform=cartopy.crs.PlateCarree())
    ax.set_title(title, fontsize=16)
    # print(data[variable].min(skipna=True).values)
    # print(data[variable].min(skipna=False).values)

    cbar = plt.colorbar(m,
                        cmap='PuBuGn',
                        extend='max',
                        extendfrac='auto',
                        pad=0.2,
                        shrink=1.0, orientation='horizontal', ax=ax)
    cbar.set_label(units, fontsize=16)
    cbar.ax.tick_params(labelsize=14)


def seasonality_marine_dust(moa, dust):
    """
    Create seasonality figure of PCHO and Dust INP burden
    :var moa: datarray-like data
    :var dust: datarray-like data
    :return: None
    """
    fig, axs = plt.subplots(1, 2, figsize=(20, 8))
    # fig.suptitle(title + ID, fontsize=18)

    m = axs[0].contourf(moa.lat, moa.month, np.log(moa),cmap='Reds')
    axs[0].set_title('INP burden from PCHO', fontsize=18)

    m = axs[1].contourf(dust.lat, dust.month, np.log(dust), cmap='Reds')
    axs[1].set_title('INP burden from Dust', fontsize=18)

    cbar = fig.colorbar(m, ax=axs,
                        orientation='horizontal',
                        extend='both',
                        shrink=1, pad=0.15, fraction=0.15, aspect=40)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.set_label('m$^{-2}$', fontsize=14)

    for ax in axs.flat:
        ax.set_xlabel('Months', fontsize=18)
        # ax.set_ylabel('Height (m)', fontsize=16)
        ax.set_ylabel('Latitude $({^0})$', fontsize=18)


        ax.tick_params(axis="x", labelsize=18)
        ax.tick_params(axis="y", labelsize=18)

    for ax in axs.flat:
        ax.label_outer()

    plt.savefig('plots/seasonality_INP_burden.png', dpi=300)
    plt.close()

def plot_global_inp_marine_dust(moa_mean, dust_mean):
    """
    This function creates a three panel figure with the global distribution of INP burden of PMOA and Dust as well as,
    the results of the PCHO/Dust ratio as log values
    :var moa_mean: dataset of temporally averaged PMOA INP burden
    :var dust_mean: dataset of temporally averaged Dust INP burden
    :return: None
    """
    fig, axs = plt.subplots(2,2, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.Robinson(central_longitude=0)})
    ax = axs.flatten()

    for a  in ax:
        a.coastlines(resolution='10m', color='black')
        a.gridlines()

    plot_each_map(ax[0], moa_mean, 'INP burden from PCHO',[1e-2, 1e2], 'INP_burden')
    plot_each_map(ax[1], dust_mean, 'INP burden from Dust',  [1e3, 1e7], 'INP_burden')

    ratio = np.where(dust_mean.INP_burden>0, moa_mean.INP_burden/dust_mean.INP_burden, 1)
    unit = 'log (PCHO/Dust)'
    m = ax[2].pcolormesh(dust_mean.lon, dust_mean.lat, np.log(ratio) ,
                        cmap='coolwarm',
                        transform=cartopy.crs.PlateCarree())
    cbar = fig.colorbar(m, ax=ax[2],
                        orientation='horizontal',
                        cmap='coolwarm', extend = 'max',
                        shrink=1, pad=0.1)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.ax.set_title(unit, fontsize=18)

    plt.savefig('./plots/mean_INP_burden_global_maps.png',dpi = 300)


def customize_arctic_plots(ax):
    """Customize axis for circular appearance of the Arctic, also draws labels"""
    for a  in ax:
        a.gridlines()
        a.coastlines(resolution='10m', color='black')
        a.set_extent([-180, 180, 60, 90],
                      ccrs.PlateCarree())
        # # compute circle
        theta = np.linspace(0, 2 * np.pi, 100)
        center, radius = [0.5, 0.5], 0.5
        verts = np.vstack([np.sin(theta), np.cos(theta)]).T
        circle = mpath.Path(verts * radius + center)
        a.set_boundary(circle, transform=a.transAxes)

        a.coastlines(color='darkgray')
        gl = a.gridlines(draw_labels=True,
                          x_inline=False,  # force labels to sit outside the map boundary
                          y_inline=False, )
        gl.bottom_labels = False
        gl.left_labels = False
        gl.top_labels = False
        gl.right_labels = False
        gl.ylocator = mticker.FixedLocator([65, 75, 85])
        gl.yformatter = LATITUDE_FORMATTER
        gl.xpadding = 8  # moves the lon labels (top & bottom) outward
        gl.ypadding = 8


def plot_arctic_inp_marine_dust(list_moa_seasons, ID):
    """
    This function creates a four-panel figure with the distribution of INP burden per seasons in the Arctic
    :var list_moa_seasons: list of datasets of INP burden [early winter, late winter, early summer, late summer]
    :var ID: string that indicates whether the data corresponds to PCHO or Dust
    :return: None
    """
    fig, axs = plt.subplots(2,2, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.NorthPolarStereo()})
    ax = axs.flatten()
    if ID == 'pcho':
        vm = [1e-2, 1e0]
    elif ID == 'dust':
        vm = [1e3, 1e7]

    _ = plot_each_map(ax[0], list_moa_seasons[0],
                      '(October-November-December)',
                      vm,
                      'INP_burden',
                      panel_arctic=True)
    _ = plot_each_map(ax[1], list_moa_seasons[1],
                      '(January-February-March)',
                      vm,
                      'INP_burden',
                      panel_arctic=True)
    _ = plot_each_map(ax[2], list_moa_seasons[2],
                      '(April-May-June)',
                      vm,
                      'INP_burden',
                      panel_arctic=True)
    m=plot_each_map(ax[3], list_moa_seasons[3],
                    '(July-August-September)',
                    vm,
                    'INP_burden',
                    panel_arctic=True)
    mymap = colormap_param()
    cbar = plt.colorbar(m, norm=colors.LogNorm(vmin=1e-04, vmax=1e4),
                        cmap=mymap, extend='max', extendfrac='auto',
                        pad=0.2,
                        shrink=1.0, orientation='horizontal',
                        ax = ax)
    cbar.set_label('m$^{-2}$', fontsize=14)
    cbar.ax.tick_params(labelsize=12)

    customize_arctic_plots(ax)
    plt.savefig(f'./plots/mean_INP_burden_arctic_maps_{ID}.png',dpi = 300)


def plot_arctic_inp_marine_dust_new_colors(list_moa_seasons):
    """
    This function creates a four-panel figure with the distribution of INP burden per seasons in the Arctic
    :var list_moa_seasons: list of datasets of INP burden [early winter, late winter, early summer, late summer]
    :var ID: string that indicates whether the data corresponds to PCHO or Dust
    :return: None
    """
    fig, axs = plt.subplots(2,2, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.NorthPolarStereo()})
    ax = axs.flatten()

    plot_each_map_new_colors(ax[0], list_moa_seasons[0],
                             '(April-May-June)',10,
                             'PuBuGn',
                             'm$^{-2}$',
                             'INP_burden')
    plot_each_map_new_colors(ax[1], list_moa_seasons[1],
                             '(July-August-September)',  10,
                             'PuBuGn',
                             'm$^{-2}$',
                             'INP_burden')
    plot_each_map_new_colors(ax[2], np.log(list_moa_seasons[0]/list_moa_seasons[2]),
                             '(April-May-June)',100,
                             'coolwarm',
                             'log (PCHO/Dust)',
                             'INP_burden')
    plot_each_map_new_colors(ax[3], np.log(list_moa_seasons[1]/list_moa_seasons[3]),
                             '(July-August-September)',  100,
                             'coolwarm',
                             'log (PCHO/Dust)',
                             'INP_burden')

    for a  in ax:
        a.coastlines(resolution='10m', color='black')
        a.gridlines()
        a.set_extent([-180, 180, 60, 90],
                      ccrs.PlateCarree())
        # # compute circle
        theta = np.linspace(0, 2 * np.pi, 100)
        center, radius = [0.5, 0.5], 0.5
        verts = np.vstack([np.sin(theta), np.cos(theta)]).T
        circle = mpath.Path(verts * radius + center)
        a.set_boundary(circle, transform=a.transAxes)

        a.coastlines(color='k')
        gl = a.gridlines(draw_labels=True,
                          x_inline=False,  # force labels to sit outside the map boundary
                          y_inline=False, )
        gl.bottom_labels = False
        gl.left_labels = False
        gl.top_labels = False
        gl.right_labels = False
        gl.ylocator = mticker.FixedLocator([65, 75, 85])
        gl.yformatter = LATITUDE_FORMATTER
        gl.xpadding = 8  # moves the lon labels (top & bottom) outward
        gl.ypadding = 8
    plt.savefig('./plots/mean_INP_burden_arctic_maps_new_colors.png',dpi = 300)



def plot_each_map_ccn(ax, data, title, vm, arctic = False):
    """
    Plots the data and customize colorbar and subplot
    :var ax:
    :var data: dataset-like of CCN burden
    :param title: string with subplot title
    :var vm: list of max and min values for the colorbar
    :param arctic: boolean to identify if we are plotting the Arctic region or not (important for the projection)
    :return: None
    """
    ax.set_title(title, fontsize=16)
    if arctic:
        m = ax.pcolormesh(data.lon, data.lat, data.CCN_burden,
                          cmap='RdPu',
                          transform=cartopy.crs.PlateCarree())
    else:
        vmin = vm[0]
        vmax = vm[1]
        norm = LogNorm(vmin=vmin, vmax=vmax, clip=True)
        m = ax.pcolormesh(data.lon, data.lat, data.CCN_burden,
                             cmap='RdPu',
                             norm=norm,
                             transform=cartopy.crs.PlateCarree())
    cbar = plt.colorbar(m, ax=ax,
                        orientation='horizontal',
                        cmap='RdPu',
                        extend='max',
                        shrink=1,
                        pad=0.1)
    cbar.locator = mticker.LogLocator(
                    base=10.0,
                    subs=(1.0, 2.0, 5.0),
                    numticks=10
                )
    cbar.update_ticks()

    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.set_label('m$^{-2}$', fontsize=18)


def plot_global_ccn(ccn_moa_off, ccn_moa_on, s, vm):
    """
    Creates three-panel plot of CCN burden with and without PMOA as well as the difference
    :var ccn_moa_off: dataset-like data with CCN burden when PMOA is not considered
    :var ccn_moa_on: dataset-like data with CCN burden when PMOA is considered
    :param s: supersaturation value
    :var vm: list of colorbar limits
    :return: None
    """
    fig, axs = plt.subplots(2, 2, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.Robinson(central_longitude=0)})
    fig.suptitle(f'Supersaturation : {str(s)}', fontsize=18)
    ax = axs.flatten()

    for a in ax[:3]:
        a.coastlines(resolution='10m', color='black')
        a.gridlines()


    plot_each_map_ccn(ax[0], ccn_moa_off, 'CCN burden SPMOAoff', vm)
    plot_each_map_ccn(ax[1], ccn_moa_on, 'CCN burden SPMOAon', vm)

    difference = ccn_moa_on-ccn_moa_off
    ax[2].set_title('CCN burden SPMOAon-SPMOAoff', fontsize=16)

    m = ax[2].pcolormesh(difference.lon, difference.lat,
                         difference.CCN_burden/1e9,
                         cmap='coolwarm',
                         vmin=-8,
                         vmax=8,
                         transform=cartopy.crs.PlateCarree())
    cbar = fig.colorbar(m, ax=ax[2],
                        orientation='horizontal',
                        cmap='coolwarm',
                        extend='both',
                        shrink=1, pad=0.1)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.set_label('10$^{9}$ m$^{-2}$', fontsize=18)

    ax[3].axis('off')

    plt.savefig(f'./plots/mean_CCN_burden_global_maps_supersat_{str(s)}.png', dpi=300)

def plot_arctic_ccn(ccn_moa_off_wi, ccn_moa_on_wi, ccn_moa_off_su, ccn_moa_on_su,  s, vm):
    """
    Creates three-panel plot of CCN burden with and without PMOA as well as the difference
    :var ccn_moa_off_wi: dataset-like data with CCN burden for winter when PMOA is not considered
    :var ccn_moa_on_wi: dataset-like data with CCN burden for winter when PMOA is considered
    :var ccn_moa_off_su: dataset-like data with CCN burden for summer when PMOA is not considered
    :var ccn_moa_on_su: dataset-like data with CCN burden for summer when PMOA is considered
    :param s: supersaturation value
    :param vm: limits of colorbar
    :return: None
    """
    fig, axs = plt.subplots(2, 3, figsize=(20, 16),
                            subplot_kw={'projection': ccrs.NorthPolarStereo()})
    fig.suptitle(f'Supersaturation : {str(s)}', fontsize=18)
    ax = axs.flatten()

    for a in ax[:3]:
        a.coastlines(resolution='10m', color='black')
        a.gridlines()


    plot_each_map_ccn(ax[0], ccn_moa_off_wi, 'CCN burden SPMOAoff', vm, arctic=True)
    plot_each_map_ccn(ax[1], ccn_moa_on_wi, 'January-February-March \n \n CCN burden SPMOAon', vm, arctic=True)
    difference_wi = ccn_moa_on_wi-ccn_moa_off_wi
    ax[2].set_title('CCN burden SPMOAon-SPMOAoff', fontsize=16)
    m = ax[2].pcolormesh(difference_wi.lon, difference_wi.lat,
                         difference_wi.CCN_burden/1e9,
                         cmap='coolwarm',
                         vmin=-vm,
                         vmax=vm,
                         transform=cartopy.crs.PlateCarree())
    cbar = fig.colorbar(m, ax=ax[2],
                        orientation='horizontal',
                        cmap='coolwarm',
                        extend='both',
                        shrink=1, pad=0.1)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.set_label('10$^{9}$ m$^{-2}$', fontsize=18)


    plot_each_map_ccn(ax[3], ccn_moa_off_su, 'CCN burden SPMOAoff', vm, arctic=True)
    plot_each_map_ccn(ax[4], ccn_moa_on_su, 'July-August-September \n \n CCN burden SPMOAon', vm, arctic=True)
    difference_su = ccn_moa_on_su-ccn_moa_off_su
    ax[5].set_title('CCN burden SPMOAon-SPMOAoff', fontsize=16)
    m = ax[5].pcolormesh(difference_su.lon, difference_su.lat,
                         difference_su.CCN_burden/1e9,
                         cmap='coolwarm',
                         vmin=-vm,
                         vmax=vm,
                         transform=cartopy.crs.PlateCarree())
    cbar = fig.colorbar(m, ax=ax[5],
                        orientation='horizontal',
                        cmap='coolwarm',
                        extend='both',
                        shrink=1, pad=0.1)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.set_label('10$^{9}$ m$^{-2}$', fontsize=18)

    customize_arctic_plots(ax)

    plt.savefig(f'./plots/mean_CCN_burden_arctic_maps_supersat_{str(s)}.png', dpi=300)


def plot_global_inp_marine(moa_mean):
    """
    Creates global map of temporally averaged marine INP concentration
    :var moa_mean: dataset-like data of marine INP concentration
    :return: None
    """
    fig, a = plt.subplots(1,1, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.Robinson(central_longitude=0)})
    # ax = axs.flatten()
    # for a  in ax:
    a.coastlines(resolution='10m', color='black')
    a.gridlines()
    vm = global_vars.threshold[global_vars.type]['global_vm']
    plot_each_map(a, moa_mean, 'INP concentration from PCHO',
                 vm, 'INP_concentration')
    fname = f'mean_marine_INP_concentration_{global_vars.type}_{global_vars.specie_name}_global_maps.png'
    plt.savefig(f'./plots/{fname}',dpi = 300)


def plot_arctic_inp_marine_new_colors(list_moa_seasons):
    """
    Creates two-panel plots of Arctic seasonally averaged marine INP concentration
    :var list_moa_seasons: list of seasons of marine INP concentration [early summer, late summer]
    :return: None
    """
    fig, axs = plt.subplots(1,2, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.NorthPolarStereo()})
    ax = axs.flatten()

    vm = global_vars.threshold[global_vars.type]['arctic_vm']
    plot_each_map_new_colors(ax[0], list_moa_seasons[0],
                             '(April-May-June)',vm,
                             'PuBuGn',
                             'm$^{-3}$',
                             'INP_concentration')
    plot_each_map_new_colors(ax[1], list_moa_seasons[1],
                             '(July-August-September)',  vm,
                             'PuBuGn',
                             'm$^{-3}$',
                             'INP_concentration')

    for a  in ax:
        a.coastlines(resolution='10m', color='black')
        a.gridlines()
        a.set_extent([-180, 180, 60, 90],
                      ccrs.PlateCarree())
        # # compute circle
        theta = np.linspace(0, 2 * np.pi, 100)
        center, radius = [0.5, 0.5], 0.5
        verts = np.vstack([np.sin(theta), np.cos(theta)]).T
        circle = mpath.Path(verts * radius + center)
        a.set_boundary(circle, transform=a.transAxes)

        a.coastlines(color='k')
        gl = a.gridlines(draw_labels=True,
                          x_inline=False,  # force labels to sit outside the map boundary
                          y_inline=False, )
        gl.bottom_labels = False
        gl.left_labels = False
        gl.top_labels = False
        gl.right_labels = False
        gl.ylocator = mticker.FixedLocator([65, 75, 85])
        gl.yformatter = LATITUDE_FORMATTER
        gl.xpadding = 8  # moves the lon labels (top & bottom) outward
        gl.ypadding = 8
    fname = f'mean_marine_INP_concentration_{global_vars.type}_{global_vars.specie_name}_arctic_maps_new_colors.png'
    plt.savefig(f'./plots/{fname}',dpi = 300)

def plot_global_pcho_ss_ratio(val_winter, val_summer):
    """
    Creates four-panel figure of PCHO to SS mass ratio for the accumulation and coarse modes
    :var val_winter: dataset-like data of marine INP concentration for winter
    :var val_summer: dataset-like data of marine INP concentration for summer
    :return: None
    """
    fig, axs = plt.subplots(2, 2, figsize=(14, 14),
                            subplot_kw={'projection': ccrs.Robinson(central_longitude=0)})
    ax = axs.flatten()

    list_vals = [val_winter, val_summer,
                 val_winter, val_summer]
    titles = ['October-November-December (acs)', 'July-August-September (acs)',
              'October-November-December (coa)', 'July-August-September (coa)']
    for idx, a in enumerate(ax):
        a.coastlines(resolution='10m', color='black')
        a.gridlines()
        if idx > 1:
            print(idx)
            var = 'ratio_cos'
            vm = 0.001
        else:
            var = 'ratio_acs'
            vm = 1.
        m = a.pcolormesh(list_vals[idx].lon, list_vals[idx].lat,
                         list_vals[idx][var],
                         cmap='rainbow',
                         transform=cartopy.crs.PlateCarree(),
                         vmax=vm, )
        a.set_title(titles[idx], fontsize=14)
        fig.colorbar(m, ax=a, label='%', orientation='horizontal')
        # m.set_label('%', labelsize=14)
        # m.ax.tick_params(labelsize=14)

    fname = f'pcho_ss_ratio_{global_vars.type}_{global_vars.specie_name}_global_maps.png'
    plt.savefig(f'./plots/{fname}', dpi=300)


