import xarray as xr

def sel_season(data, months, all_lats=True):
    if not all_lats:
        data_section = data.where(data.lat > 0, drop=True)
    else:
        data_section = data
    data_season = data_section.where((data_section.time.dt.month >= months[0]) &
              (data_section.time.dt.month <= months[1]), drop=True)
    return data_season

def zonal_time_mean(data):
    data_mean = data.mean(dim=['time', 'lon'], skipna=True)
    return data_mean

def fifteen_yr_mean(data):
    data_90_04 = data.where((data.time.dt.year>1989)&
               (data.time.dt.year<2005),
               drop=True)
    data_05_19 = data.where((data.time.dt.year>2005)&
               (data.time.dt.year<2020),
               drop=True)
    return data_90_04, data_05_19