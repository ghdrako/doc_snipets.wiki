* Rename table 
```
ALTER TABLE suppliers RENAME TO product_suppliers;
```
* Change the data type of the column 
```
ALTER TABLE products  ALTER COLUMN discount_percentage SET DATA TYPE integer;
```
An alter native way to change the data type of a column in PostgreSQL is by utilizing the ``USING`` clause within the ``ALTER TABLE`` statement. This clause allows you to specify a conversion expression for more complex type transformations.
```
ALTER TABLE sales   ALTER COLUMN order_date TYPE DATE  USING order_date::date;
```

``order_date::date`` is the conversion expression applied to each i example text value in the order_date column to cast it into the desired date format. This method is particularly useful for handling more intricate data type conversions.
* drop column
```
ALTER TABLE product_suppliers  DROP COLUMN address;
```
* Add a unique constraint
```
ALTER TABLE products  ADD CONSTRAINT unique_product_name UNIQUE (product_name);
```