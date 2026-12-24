def feature_building (tdf):
       tdf = tdf.value_counts(['occ_date','year','month','day']).reset_index(name="count")
       tdf = tdf.sort_values(by=['occ_date'], ascending=True)
       
       # Adding lag features.
       tdf["prev_month"] = tdf["count"].shift(30)
       tdf["prev_week"]  = tdf["count"].shift (7)
       tdf["prev_year"]  = tdf["count"].shift(365)
       tdf["prev_day"]  = tdf["count"].shift(1)
       tdf["rolling_3"]  = tdf["count"].shift(1).rolling(3).mean()
       tdf = tdf.dropna()
       return tdf


def data_splitting (tdf,features):
    train = tdf[tdf['year'] < 2025]
    test = tdf[tdf['year'] == 2025]
    x_train = train[features]
    y_train = train['count']
    x_test = test[features]
    y_test = test['count']
    return x_train,x_test,y_train,y_test
