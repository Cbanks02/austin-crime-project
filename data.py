
import pandas as pd
from sodapy import Socrata
import openmeteo_requests
import requests_cache
from retry_requests import retry
from dotenv import load_dotenv
import os
load_dotenv()


def get_data():

    api_key = os.getenv("api_key")
    all_data = []
    offset = 0
    limit = 2000
    client = Socrata('data.austintexas.gov', api_key)

    while True:
        results = client.get("fdj4-gpfu", 
        limit=limit,
        offset=offset,
        where="occ_date >= '2015-01-01T00:00:00.000'")

        if not results:
                break
        all_data.extend(results)
        offset+=limit

    df = pd.DataFrame.from_records(all_data) 
        
    df.to_csv('data/raw_austin_crime.csv')
    return df


def weather():

    # Setup the Open-Meteo API client with cache and retry on error
    cache_session = requests_cache.CachedSession('.cache', expire_after = -1)
    retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
    openmeteo = openmeteo_requests.Client(session = retry_session)

        # Make sure all required weather variables are listed here
        # The order of variables in hourly or daily is important to assign them correctly below
        
        # Less than 10'000 API calls per day, 5'000 per hour and 600 per minute. 

    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": 30.2672,
        "longitude": -97.7431,
        "start_date": "2015-01-01",
        "end_date": "2025-12-31",
        "daily": ["temperature_2m_mean","sunshine_duration", "rain_sum", "snowfall_sum", "cloud_cover_mean", "wind_speed_10m_max"],
        "timezone": "America/Chicago",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        }

    responses = openmeteo.weather_api(url, params = params)

    # Process first location. Add a for-loop for multiple locations or weather models
    response = responses[0]
    print(f"Coordinates: {abs(response.Latitude())}°{'S' if response.Latitude() < 0 else 'N'} {abs(response.Longitude())}°{'W' if response.Longitude() < 0 else 'E'}")
    print(f"Elevation: {response.Elevation()} m asl")
    print(f"Timezone: {response.Timezone()}{response.TimezoneAbbreviation()}")
    print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

    # Process daily data. The order of variables needs to be the same as requested.
    daily = response.Daily()
    daily_temperature_2m_mean = daily.Variables(0).ValuesAsNumpy()
    daily_sunshine_duration = daily.Variables(1).ValuesAsNumpy()
    daily_rain_sum = daily.Variables(2).ValuesAsNumpy()
    daily_snowfall_sum = daily.Variables(3).ValuesAsNumpy()
    daily_cloud_cover_mean = daily.Variables(4).ValuesAsNumpy()
    daily_wind_speed_10m_max = daily.Variables(5).ValuesAsNumpy()
    

    daily_data = {
        "date": pd.date_range(
            start = pd.to_datetime(daily.Time(), unit = "s", utc = True),
            end =  pd.to_datetime(daily.TimeEnd(), unit = "s", utc = True),
            freq = pd.Timedelta(seconds = daily.Interval()),
            inclusive = "left"
        ).tz_convert(response.Timezone().decode())
    }

    daily_data["temperature_2m_mean"] = daily_temperature_2m_mean
    daily_data["sunshine_duration"] = daily_sunshine_duration
    daily_data["rain_sum"] = daily_rain_sum
    daily_data["snowfall_sum"] = daily_snowfall_sum
    daily_data["cloud_cover_mean"] = daily_cloud_cover_mean
    daily_data["wind_speed_10m_max"] = daily_wind_speed_10m_max
    

    daily_dataframe = pd.DataFrame(data = daily_data)
    print("\nDaily data\n", daily_data)

    daily_dataframe.to_csv('data/weather.csv',index=False)

    return (daily_dataframe)


