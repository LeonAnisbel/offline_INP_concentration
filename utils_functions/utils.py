def sel_season(data, months, all_lats=True):
    """Select months
    :var data: dataset-like
    :var months: list of months
    :var all_lats: whether to select all latitudes
    :return dataset with the selected months"""
    if not all_lats:
        data_section = data.where(data.lat > 0, drop=True)
    else:
        data_section = data
    data_season = data_section.where((data_section.time.dt.month >= months[0]) &
              (data_section.time.dt.month <= months[1]), drop=True)
    return data_season

def zonal_time_mean(data):
    """Compute seasonal zonal mean
    :var data: dataset-like data with time and longitude dimension
    :return datasets of zonal and temporal means """
    data_mean = data.mean(dim=['time', 'lon'], skipna=True)
    return data_mean

def fifteen_yr_mean(data):
    """Compute temporal means for 15-year periods: 1990-2004 and 2005-2019
    :var data: dataset-like data with time dimension
    :returns: temporal means for the two 15-year periods
    """
    data_90_04 = data.where((data.time.dt.year>1989)&
               (data.time.dt.year<2005),
               drop=True)
    data_05_19 = data.where((data.time.dt.year>2005)&
               (data.time.dt.year<2020),
               drop=True)
    return data_90_04, data_05_19