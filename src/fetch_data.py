"""
fetch_data.py
-------------
Fetches precipitation data from Meteostat and downloads shapefiles for South Carolina.
"""

from meteostat import Stations, Daily
from datetime import datetime
import pandas as pd
import geopandas as gpd

def fetch_precipitation(lat=34.0007, lon=-81.0348, start_year=2015, end_year=2024):
    """
    Fetch yearly precipitation data for a given location (lat/lon).
    Returns a DataFrame with Year, Precipitation_mm, Precipitation_in
    """
    stations = Stations().nearby(lat, lon)
    station = stations.fetch(1)
    station_id = station.index[0]

    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    data = Daily(station_id, start, end).fetch()

    precip = data[['prcp']].resample('Y').sum().reset_index()
    precip['Year'] = precip['time'].dt.year
    precip = precip[['Year', 'prcp']].rename(columns={'prcp':'Precipitation_mm'})
    precip['Precipitation_in'] = precip['Precipitation_mm'] / 25.4

    return precip

def fetch_south_carolina_geojson(url=None):
    """
    Fetch South Carolina GeoJSON map data.
    Default URL is PublicaMundi repository.
    Returns GeoDataFrame
    """
    if url is None:
        url = "https://raw.githubusercontent.com/PublicaMundi/MappingAPI/master/data/geojson/us-states.json"
    usa = gpd.read_file(url)
    sc = usa[usa['name'] == 'South Carolina']
    return sc