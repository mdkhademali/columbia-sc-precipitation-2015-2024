"""
preprocess.py
-------------
Data cleaning and smoothing for precipitation data.
"""

import numpy as np
import pandas as pd

def smooth_precipitation(precip_df, window=2):
    """
    Smooth yearly precipitation data using rolling average and cap outliers.
    Returns original DataFrame with added 'Smoothed' column.
    """
    df = precip_df.copy()
    cap = df['Precipitation_mm'].quantile(0.95)
    df['Precipitation_mm'] = np.minimum(df['Precipitation_mm'], cap)
    df['Smoothed'] = df['Precipitation_mm'].rolling(window, center=True).mean()
    df.fillna(method='bfill', inplace=True)
    df.fillna(method='ffill', inplace=True)
    return df