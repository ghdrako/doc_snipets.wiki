https://www.sqlalchemy.org/

```
from sqlalchemy import create_engine
import pandas as pd

cnxn_string = ("postgresql+psycopg2://{username}:{pswd}"
"@{host}:{port}/{database}")
print(cnxn_string)

engine = create_engine(cnxn_string.format(
username="your_username",
pswd="your_password",
host="your_host",
port=5432,
database="your_database_name"))

engine.execute("SELECT * FROM customers LIMIT 2;").fetchall()
// use SQLAlchemy Engine object to read data into a Pandas DataFrame
customers_data = pd.read_sql_table('customers', engine) 
```

The Pandas read_sql_table function requires two parameters: the
name of a table and the connectable database (in this case, the SQLAlchemy Engine).
Alternatively, we can use the read_sql_query function, which takes a query string
instead of a table name.

```
query = """
SELECT city,
COUNT(1) AS number_of_customers,
COUNT(NULLIF(gender, 'M')) AS female,
COUNT(NULLIF(gender, 'F')) AS male
FROM customers
WHERE city IS NOT NULL
GROUP BY 1
ORDER BY 2 DESC
LIMIT 10
"""

top_cities_data = pd.read_sql_query(query, engine)

ax = top_cities_data.plot.bar('city', y=['female', 'male'], title='Number of Customers by Gender and City')
```
#### Writing Data to the Database Using Python
Pandas DataFrame can be write data back to the database using the Pandas to_sql(…) function, which requires two parameters: the name of the
table to write to and the connection. Best of all, the to_sql(…) function also creates the target table for us by inferring column types using a DataFrame's data types.

```
top_cities_data.to_sql('top_cities_data', engine,
index=False, if_exists='replace')
```

