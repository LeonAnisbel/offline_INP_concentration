import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.ticker import FuncFormatter


def zonal_mean_FF(moa_1,moa_2, dust_1, dust_2, temp_1,temp_2, ID, Cnf):
    font = 22
    title,clevs,color,vmi,vma,unit,f = Cnf[0],Cnf[1],Cnf[2],Cnf[3],Cnf[4],Cnf[5],Cnf[6]

    fig, axes = plt.subplots(2, 2,figsize=(22,16))
    axs = axes.flatten()
    print(axs)

    fig.suptitle(title+ ID, fontsize=18)

    cmap1 = mcolors.ListedColormap(color)
    norm1 = mcolors.BoundaryNorm(clevs, cmap1.N, extend = 'neither')
    m = axs[0].contourf(moa_1.lat, moa_1.plev/100, moa_1*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[0].contour(temp_1.lat, temp_1.plev/100, temp_1,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[0].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[0].set_title('PMOA (February)', fontsize=font)
    axs[0].invert_yaxis()


    m = axs[1].contourf(moa_2.lat, moa_2.plev/100, moa_2*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[1].contour(temp_2.lat, temp_2.plev/100, temp_2,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[1].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2 )
    axs[1].invert_yaxis()
    axs[1].set_title('PMOA (September)', fontsize=font)



    m = axs[2].contourf(dust_1.lat, dust_1.plev/100, dust_1*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[2].contour(temp_1.lat, temp_1.plev/100, temp_1,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[2].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2)
    axs[2].invert_yaxis()
    axs[2].set_title('Dust (February)', fontsize=font)



    m = axs[3].contourf(dust_2.lat, dust_2.plev/100,dust_2*f,vmin = vmi, vmax = vma,
                        levels = clevs,colors = color)
    CS = axs[3].contour(temp_2.lat, temp_2.plev/100,temp_2,colors=('k',),
                        levels = [-35,-20,-10,0],linewidths=(1,),)
    axs[3].clabel(CS, fmt='%2.f', colors='k', fontsize=font-2 )
    axs[3].invert_yaxis()
    axs[3].set_title('Dust (September)', fontsize=font)


    fmt = lambda clevs, pos: '{:.1e}'.format(clevs)

    cbar = fig.colorbar(m, ax = axs,
                        orientation = 'horizontal',
                        ticks = clevs,format=FuncFormatter(fmt),
                        shrink = 1, pad = 0.15,fraction=0.15,aspect = 40)
    cbar.ax.tick_params(labelsize=font, labelrotation=0)
    cbar.ax.set_title(unit,fontsize=font+2)

    for ax in axs.flat:
        ax.set_xlabel('Latitud $({^0})$', fontsize=font)
        ax.set_ylabel('Pressure (hPa)', fontsize=font)
        ax.set_ylim(1000,200)
        ax.tick_params(axis="x", labelsize=font)
        ax.tick_params(axis="y", labelsize=font)

    for ax in axs.flat:
        ax.label_outer()

    plt.savefig(title + ID + '.png',dpi = 300)
    plt.close()


## Function to plot ratio
def zonal_mean_FF_MOA_DUST(moa_1,moa_2, dust_1, dust_2, temp_1,temp_2, ID, Cnf_ratio):
    title, clevs, color, vmi, vma, unit, f = (Cnf_ratio[0], Cnf_ratio[1], Cnf_ratio[2], Cnf_ratio[3],
                                              Cnf_ratio[4], Cnf_ratio[5], Cnf_ratio[6])

    fig, axs = plt.subplots(1, 2, figsize=(20, 8))
    fig.suptitle(title + ID, fontsize=18)

    cmap1 = mcolors.ListedColormap(color)
    norm1 = mcolors.BoundaryNorm(clevs, cmap1.N, extend='neither')
    ratio1 = moa_1/dust_1
    m = axs[0].contourf(moa_1.lat, moa_1.plev/100, np.log(ratio1) , vmin=vmi, vmax=vma,
                        levels=clevs, colors=color)
    CS = axs[0].contour(temp_1.lat, temp_1.plev/100, temp_1, colors=('k',),
                        levels=[-35, -20, -10, 0], linewidths=(1,), )
    axs[0].clabel(CS, fmt='%2.f', colors='k', fontsize=14)
    axs[0].set_title('N$_{imm}$ MOA/Dust (September)', fontsize=18)
    axs[0].invert_yaxis()

    ratio2 = moa_2/dust_2
    m = axs[1].contourf(moa_2.lat, moa_2.plev/100, np.log(ratio2) , vmin=vmi, vmax=vma,
                        levels=clevs, colors=color)
    CS = axs[1].contour(temp_2.lat, temp_2.plev/100, temp_2, colors=('k',),
                        levels=[-35, -20, -10, 0], linewidths=(1,), )
    axs[1].clabel(CS, fmt='%2.f', colors='k', fontsize=14)
    axs[1].set_title('N$_{imm}$ MOA/Dust (September)', fontsize=18)
    axs[1].invert_yaxis()

    cbar = fig.colorbar(m, ax=axs,
                        orientation='horizontal',
                        ticks=clevs, extend = 'both',
                        shrink=1, pad=0.15, fraction=0.15, aspect=40)
    cbar.ax.tick_params(labelsize=18, labelrotation=0)
    cbar.ax.set_title(unit, fontsize=18)

    for ax in axs.flat:
        ax.set_xlabel('Latitud $({^0})$', fontsize=18)
        # ax.set_ylabel('Height (m)', fontsize=16)
        ax.set_ylabel('Pressure (hPa)', fontsize=18)

        # ax.set_ylim(50,10000)
        ax.set_ylim(1000,200)

        ax.tick_params(axis="x", labelsize=18)
        ax.tick_params(axis="y", labelsize=18)

    for ax in axs.flat:
        ax.label_outer()

    plt.savefig(title + ID + 'plev_1990.png', dpi=300)
    plt.close()


def zonal_isotherm(Temp,rate,height,title,lab,out_dir):

    fig = plt.figure()
    ax = fig.add_subplot(111)
    ax.plot(Temp.lat,rate[0],'bo', label = 'February')
    ax.plot(Temp.lat,rate[1],'ro', label = 'September')

    ax.legend(loc=0)
    ax.set_ylim(-3,3)
    ax.grid()
    ax.set_xlabel('Latitud (${^o}$)')
    ax.set_ylabel('$N_{imm}$ $log(\dfrac{MOA}{Dust})$')
    #
    ax2 = ax.twinx()
    ax2.plot(Temp.lat,height[0],'b--', label = lab +  'February')
    ax2.plot(Temp.lat,height[1],'r--', label = lab +  'September')
    ax2.set_ylabel('Height (km)')
    ax2.set_ylim(0, 10)
    ax2.legend(loc=2)

    zero = len(rate[0]) * [0]
    ax.plot(Temp.lat,zero,'k-')

    plt.title(title)

    plt.savefig(out_dir + lab +'.png')

