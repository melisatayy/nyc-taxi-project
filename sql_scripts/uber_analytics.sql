-- 1. Average Tip by Payment Type
SELECT 
    b.payment_type_name, 
    AVG(a.tip_amount) AS avg_tip
FROM fact_table a 
JOIN payment_type_dim b ON a.payment_type_id = b.payment_type_id
GROUP BY b.payment_type_name;

-- 2. Top 10 Pickup Locations by Trip Count
SELECT 
    p.pickup_latitude,
    p.pickup_longitude,
    COUNT(f.trip_id) AS trip_count
FROM fact_table f
JOIN pickup_location_dim p ON f.pickup_location_id = p.pickup_location_id
GROUP BY p.pickup_latitude, p.pickup_longitude
ORDER BY trip_count DESC
LIMIT 10;

-- 3. Total Trips by Passenger Count
SELECT 
    pc.passenger_count,
    COUNT(f.trip_id) AS total_trips
FROM fact_table f
JOIN passenger_count_dim pc ON f.passenger_count_id = pc.passenger_count_id
GROUP BY pc.passenger_count
ORDER BY pc.passenger_count;

-- 4. Average Fare by Hour
SELECT 
    d.pick_hour,
    ROUND(AVG(f.fare_amount)::numeric, 2) AS avg_fare
FROM fact_table f
JOIN datetime_dim d ON f.datetime_id = d.datetime_id
GROUP BY d.pick_hour
ORDER BY d.pick_hour;

-- 5. Create Analytics Table for Looker
CREATE TABLE table_analytic_for_looker AS (
    SELECT 
        f.trip_id,
        f.VendorID,
        d.tpep_pickup_datetime,
        d.tpep_dropoff_datetime,
        p.passenger_count,
        t.trip_distance,
        r.rate_code_name,
        pick.pickup_latitude,
        pick.pickup_longitude,
        drop_loc.dropoff_latitude, 
        drop_loc.dropoff_longitude,
        pay.payment_type_name,
        f.fare_amount,
        f.extra,
        f.mta_tax,
        f.tip_amount,
        f.tolls_amount,
        f.improvement_surcharge,
        f.total_amount
    FROM 
        fact_table f
        JOIN datetime_dim d ON f.datetime_id = d.datetime_id
        JOIN passenger_count_dim p ON p.passenger_count_id = f.passenger_count_id  
        JOIN trip_distance_dim t ON t.trip_distance_id = f.trip_distance_id  
        JOIN rate_code_dim r ON r.rate_code_id = f.rate_code_id  
        JOIN pickup_location_dim pick ON pick.pickup_location_id = f.pickup_location_id
        JOIN dropoff_location_dim drop_loc ON drop_loc.dropoff_location_id = f.dropoff_location_id
        JOIN payment_type_dim pay ON pay.payment_type_id = f.payment_type_id
);

-- 6. Select All from the new table
SELECT * FROM table_analytic_for_looker;
