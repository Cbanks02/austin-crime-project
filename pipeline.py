import pandas as pd
from cleaning import basic_cleaning,filter_theft,austin_rent,weather_data,unemployment_rate,south_cpi
from features import feature_building

def data_pipeline():
       df = pd.read_csv('data/raw_austin_crime.csv')
       wea =pd.read_csv('data/weather.csv')
       rent = pd.read_csv('data/austin_rent.csv')
       rate = pd.read_csv('data/austin_unemployment_rate.csv')
       cpi = pd.read_csv('data/south_region_cpi.csv')
       dft = basic_cleaning(df)
       ft = filter_theft(dft)
       fb = feature_building(ft)
       weather = weather_data(fb,wea)
       ar = austin_rent(weather,rent)
       ur = unemployment_rate(ar,rate)
       df = south_cpi(ur,cpi)
       return df
