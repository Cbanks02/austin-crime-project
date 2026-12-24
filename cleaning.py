
import pandas as pd 

def basic_cleaning(df):

       #Cleaning
       df = df.map(lambda x : x.strip() if isinstance(x,str) else x) #strip
       df = df.map(lambda x : None if isinstance(x,str) and x.strip()=='' else x) #null
       df = df.drop_duplicates(keep='first')


       #date time 
       df['clearance_date'] =pd.to_datetime(df['clearance_date'])
       df['clearance_dt'] = df['clearance_date'].dt.date
       df = df.drop(columns=['clearance_date'])
       df = df.rename(columns={'clearance_dt':'clearance_date'})


       df['occ_date_time'] = pd.to_datetime(df['occ_date_time'])
       df['occ_time'] = df['occ_date_time'].dt.time
       df['occ_date'] = pd.to_datetime(df['occ_date_time'].dt.normalize())

       df['rep_date_time'] = pd.to_datetime(df['rep_date_time'])
       df['rep_time'] = df['rep_date_time'].dt.time
       df['rep_date'] = df['rep_date_time'].dt.date

       df = df.dropna(subset='incident_report_number')

       df = df[['incident_report_number', 'crime_type', 'ucr_code',
              'family_violence', 'occ_date', 'occ_time', 'rep_date', 'rep_time', 'location_type',
              'council_district', 'sector', 'district', 'clearance_status',
              'clearance_date','category_description']]
       return (df)

def filter_theft(df):

       df['year'] = df['occ_date'].dt.year
       df['month'] = df['occ_date'].dt.month
       df['day'] = df['occ_date'].dt.day
       df = df[df['occ_date'] < '2026']

       # group this 
       TPC = ['THEFT',
       'THEFT BY SHOPLIFTING',
       'THEFT OF SERVICE',
       'THEFT FROM PERSON',
       'THEFT OF BICYCLE',
       'THEFT FROM BUILDING',
       'IDENTITY THEFT',
       'IDENTITY THEFT-TAX RETURNS',
       'THEFT OF HEAVY EQUIPMENT',
       'THEFT OF METAL',
       'THEFT OF TRAILER',
       'THEFT BY EXTORTION',
       'THEFT- APPROPRIATE STOLEN PROP',
       'THEFT BY EMBEZZLEMENT',
       'THEFT/TILL TAPPING',
       'THEFT BY FALSE PRETEXT/BUNCO',
       'THEFT BY PUBLIC SERVANT',
       'TELECOMMUNICATION CRIMES/OTHER',
       'MAIL THEFT',
       'THEFT OF TELECOMMUNICATION SRV',
       'THEFT-NO SUSPECT/FOLLOWUP',
       'ATT THEFT',
       'THEFT OF CRYPTOCURRENCY',
       'THEFT BY WIRE']

       # # Build new table
       tdf = df[df['crime_type'].isin(TPC)]

       return tdf

def weather_data(df,weather):

       weather['date'] = pd.to_datetime(weather['date'].str[:10])
       weather['occ_date'] = weather['date']
       weather = weather.drop(columns='date')
       df = df.merge(weather, on='occ_date',how='inner')
       return df

def austin_rent(df,rent):

       rent.columns = rent.columns.str.lower()

       df = df.merge(rent,on=['year','month'],how='inner')

       return df


def unemployment_rate(df,rate):

       rate.columns = rate.columns.str.lower()

       df = df.merge(rate,on=['month','year'],how='inner')

       return df

def south_cpi (df,cpi):

       cpi.columns = cpi.columns.str.lower()

       df = df.merge(cpi,on=['month','year'],how = 'inner')

       return df
       