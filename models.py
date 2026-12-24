from sklearn.ensemble import RandomForestRegressor
import pandas as pd
from sklearn.linear_model import LinearRegression
from lightgbm import LGBMRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score


def run_models(x_train,x_test,y_train,y_test,string):

    #Linear Regession 

    lr = LinearRegression()
    lr.fit(x_train,y_train)

    y_predict_test = lr.predict(x_test)

    lr_mae = mean_absolute_error(y_test, y_predict_test)
    lr_r2 = r2_score(y_test,y_predict_test)


    #Random Forest Regressor

    rf_r = RandomForestRegressor(random_state=42)
    rf_r.fit(x_train,y_train)

    y_predict_test = rf_r.predict(x_test)

    rf_mae = mean_absolute_error(y_test, y_predict_test)
    rf_r2 = r2_score(y_test,y_predict_test)


    #Light Gradient Boosting Machine (LGBM) Regressor

    lgb = LGBMRegressor(verbose=-1,random_state=42)
    lgb.fit(x_train,y_train)

    y_predict_test =lgb.predict(x_test)

    lgb_mae= mean_absolute_error (y_test,y_predict_test)
    lgb_r2 = r2_score(y_test,y_predict_test)

    results = pd.DataFrame({'Feature': string,
                            'Model': ['Linear Regression', 'Random Forest','LGBM'],
                            'MAE':[lr_mae,rf_mae,lgb_mae],
                            'r2' :[lr_r2,rf_r2,lgb_r2]})

    return results


# Prediction Counts


    #Linear Regession

def lr_counts2025(x_train,x_test,y_train, y_test):

    lr = LinearRegression()
    lr.fit(x_train,y_train)

    y_predict_test = lr.predict(x_test)

    results = pd.DataFrame({
        'month' : x_test["month"],
        'day' : x_test["day"],
        'count' : y_predict_test,
    })

    return results


    #Random Forest Regressor

def rf_counts2025(x_train,x_test,y_train, y_test):

    rf_r = RandomForestRegressor(random_state=42)
    rf_r.fit(x_train,y_train)

    y_predict_test = rf_r.predict(x_test)

    results = pd.DataFrame({
        'month' : x_test["month"],
        'day' : x_test["day"],
        'count' : y_predict_test,
    })

    return results


    #Light Gradient Boosting Machine (LGBM) Regressor

def lgb_counts2025(x_train,x_test,y_train, y_test):

    lgb = LGBMRegressor(verbose=-1,random_state=42)
    lgb.fit(x_train,y_train)

    y_predict_test = lgb.predict(x_test)

    results = pd.DataFrame({
        'month' : x_test["month"],
        'day' : x_test["day"],
        'count' : y_predict_test,
    })

    return results

def naive_baselines(tdf):
    tdf = tdf.copy()
    tdf['dow'] = tdf['occ_date'].dt.dayofweek

    train = tdf[tdf['year'] < 2025]
    test = tdf[tdf['year'] == 2025]
    last_year = train[train['year'] == 2024]
    y = test['count']

    preds = {
        'Same day last week': test['prev_week'],
        '2024 average': pd.Series(last_year['count'].mean(), index=test.index),
        '2024 weekday average': test['dow'].map(last_year.groupby('dow')['count'].mean()),
    }

    return pd.DataFrame({
        'Feature': 'Baseline',
        'Model': list(preds.keys()),
        'MAE': [mean_absolute_error(y, p) for p in preds.values()],
        'r2': [r2_score(y, p) for p in preds.values()],
    })