#### Creating Histograms with Postgres

Given the number of buckets and max/min value, width_bucket returns the index for the bucket that a value will fall. 
```
SELECT value, width_bucket(value, 0, 100, 10) AS bucket FROM generate_series(0, 100) AS value;
```
