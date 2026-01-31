import pandas as pd
import numpy as np
if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
@transformer
def transform(df, *args, **kwargs):

    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])
    
    df = df.drop_duplicates().reset_index(drop=True)
    
    df['passenger_count'] = df['passenger_count'].fillna(1).astype(int)
    df['RatecodeID'] = df['RatecodeID'].fillna(1).astype(int)
    df['payment_type'] = df['payment_type'].fillna(1).astype(int)
    df['trip_distance'] = df['trip_distance'].fillna(0).astype(float)
    df['fare_amount'] = df['fare_amount'].fillna(0).astype(float)
    df['total_amount'] = df['total_amount'].fillna(0).astype(float)
    df['tip_amount'] = df['tip_amount'].fillna(0).astype(float)
    df['tolls_amount'] = df['tolls_amount'].fillna(0).astype(float)
    df['extra'] = df['extra'].fillna(0).astype(float)
    df['mta_tax'] = df['mta_tax'].fillna(0).astype(float)
    df['improvement_surcharge'] = df['improvement_surcharge'].fillna(0).astype(float)

    df.loc[(df['pickup_latitude'] == 0) | (df['pickup_longitude'] == 0), 
           ['pickup_latitude', 'pickup_longitude']] = np.nan
    df.loc[(df['dropoff_latitude'] == 0) | (df['dropoff_longitude'] == 0), 
           ['dropoff_latitude', 'dropoff_longitude']] = np.nan
    
    df.loc[df['fare_amount'] < 0, 'fare_amount'] = 0
    df.loc[df['total_amount'] < 0, 'total_amount'] = 0
    
    df['trip_id'] = df.index

    datetime_dim = df[['tpep_pickup_datetime', 'tpep_dropoff_datetime']].reset_index(drop=True)
    datetime_dim['pick_hour'] = datetime_dim['tpep_pickup_datetime'].dt.hour.astype(int)
    datetime_dim['pick_day'] = datetime_dim['tpep_pickup_datetime'].dt.day.astype(int)
    datetime_dim['pick_month'] = datetime_dim['tpep_pickup_datetime'].dt.month.astype(int)
    datetime_dim['pick_year'] = datetime_dim['tpep_pickup_datetime'].dt.year.astype(int)
    datetime_dim['pick_weekday'] = datetime_dim['tpep_pickup_datetime'].dt.weekday.astype(int)
    datetime_dim['drop_hour'] = datetime_dim['tpep_dropoff_datetime'].dt.hour.astype(int)
    datetime_dim['drop_day'] = datetime_dim['tpep_dropoff_datetime'].dt.day.astype(int)
    datetime_dim['drop_month'] = datetime_dim['tpep_dropoff_datetime'].dt.month.astype(int)
    datetime_dim['drop_year'] = datetime_dim['tpep_dropoff_datetime'].dt.year.astype(int)
    datetime_dim['drop_weekday'] = datetime_dim['tpep_dropoff_datetime'].dt.weekday.astype(int)
    datetime_dim['datetime_id'] = datetime_dim.index
    datetime_dim = datetime_dim[['datetime_id', 'tpep_pickup_datetime', 'pick_hour', 'pick_day', 
                                  'pick_month', 'pick_year', 'pick_weekday', 'tpep_dropoff_datetime', 
                                  'drop_hour', 'drop_day', 'drop_month', 'drop_year', 'drop_weekday']]
    
    passenger_count_dim = df[['passenger_count']].reset_index(drop=True)
    passenger_count_dim['passenger_count_id'] = passenger_count_dim.index
    passenger_count_dim = passenger_count_dim[['passenger_count_id', 'passenger_count']]
    
    trip_distance_dim = df[['trip_distance']].reset_index(drop=True)
    trip_distance_dim['trip_distance_id'] = trip_distance_dim.index
    trip_distance_dim = trip_distance_dim[['trip_distance_id', 'trip_distance']]
    
    rate_code_type = {1: 'Standard', 2: 'JFK', 3: 'Newark', 4: 'Nassau', 5: 'Negotiated', 6: 'Group'}
    rate_code_dim = df[['RatecodeID']].reset_index(drop=True)
    rate_code_dim['rate_code_id'] = rate_code_dim.index
    rate_code_dim['rate_code_name'] = rate_code_dim['RatecodeID'].map(rate_code_type).fillna('Unknown')
    rate_code_dim = rate_code_dim[['rate_code_id', 'RatecodeID', 'rate_code_name']]
    
    pickup_location_dim = df[['pickup_longitude', 'pickup_latitude']].reset_index(drop=True)
    pickup_location_dim['pickup_location_id'] = pickup_location_dim.index
    pickup_location_dim = pickup_location_dim[['pickup_location_id', 'pickup_latitude', 'pickup_longitude']]
    
    dropoff_location_dim = df[['dropoff_longitude', 'dropoff_latitude']].reset_index(drop=True)
    dropoff_location_dim['dropoff_location_id'] = dropoff_location_dim.index
    dropoff_location_dim = dropoff_location_dim[['dropoff_location_id', 'dropoff_latitude', 'dropoff_longitude']]
    
    payment_type_name = {1: 'Credit card', 2: 'Cash', 3: 'No charge', 4: 'Dispute', 5: 'Unknown', 6: 'Voided trip'}
    payment_type_dim = df[['payment_type']].reset_index(drop=True)
    payment_type_dim['payment_type_id'] = payment_type_dim.index
    payment_type_dim['payment_type_name'] = payment_type_dim['payment_type'].map(payment_type_name).fillna('Unknown')
    payment_type_dim = payment_type_dim[['payment_type_id', 'payment_type', 'payment_type_name']]
    
    fact_table = (df.merge(passenger_count_dim, left_on='trip_id', right_on='passenger_count_id')
                   .merge(trip_distance_dim, left_on='trip_id', right_on='trip_distance_id')
                   .merge(rate_code_dim, left_on='trip_id', right_on='rate_code_id')
                   .merge(pickup_location_dim, left_on='trip_id', right_on='pickup_location_id')
                   .merge(dropoff_location_dim, left_on='trip_id', right_on='dropoff_location_id')
                   .merge(datetime_dim, left_on='trip_id', right_on='datetime_id')
                   .merge(payment_type_dim, left_on='trip_id', right_on='payment_type_id'))
    
    fact_table = fact_table[['trip_id', 'VendorID', 'datetime_id', 'passenger_count_id', 
                              'trip_distance_id', 'rate_code_id', 'store_and_fwd_flag', 
                              'pickup_location_id', 'dropoff_location_id', 'payment_type_id', 
                              'fare_amount', 'extra', 'mta_tax', 'tip_amount', 'tolls_amount', 
                              'improvement_surcharge', 'total_amount']]
    
    return {
        'datetime_dim': datetime_dim,
        'passenger_count_dim': passenger_count_dim,
        'trip_distance_dim': trip_distance_dim,
        'rate_code_dim': rate_code_dim,
        'pickup_location_dim': pickup_location_dim,
        'dropoff_location_dim': dropoff_location_dim,
        'payment_type_dim': payment_type_dim,
        'fact_table': fact_table
    }