* https://www.postgresonline.com/journal/index.php?/archives/401-Multirange-types-in-PostgreSQL-14.html#extended
* https://www.postgresql.org/docs/current/rangetypes.html
* https://www.postgresql.org/docs/current/functions-range.html

Range types are a unique feature of PostgreSQL, managing two dimensions of data in a single column, and allowing advanced processing.range types come with implicit quality checks.

The main example is the ``daterange`` data type, which stores as a single value a lower and an upper bound of the range as a single value. This allows PostgreSQL to implement a concurrent safe check against _overlapping_ ranges.
```
create table rates 
 ( 
 currency text, 
 validity daterange, 
 rate numeric, 
  exclude using gist (currency with =, validity with &&) 
 );

insert into rates(currency, validity, rate) 
 select currency, 
 daterange(date, 
 lead(date) over(partition by currency 
 order by date), 
 '[)' 
 ) 
 as validity, 
 rate 
 from raw.rates 
 order by date;

```
The ratę table registers the rate value for a currency and a validity period, and uses an exclusion constraint that guarantees non-overlapping validity period for any given currency:
```
1 exclude using gist (currency with =, validity with &&) 
```
This expression reads: exclude any tuple where the currency is=to an existing currency in our table And where the validityis overlapping with (&&) any existing validity in our table. This exclusion constraint is implemented in PostgreSQL using a GiST index.

By default,GiSTin PostgreSQL doesn’t support one-dimensional data types that are meant to be covered byB-treeindexes. With exclusion constraints though, it’s very interesting to extendGiSTsupport for one-dimensional data types, and so we install thebtree_gistextension, provided in PostgreSQL contrib package.
```
select rate 2 from rates 3 where currency = 'Euro' 4 and validity @> date '2017-05-18';
```
The operator ``@>``reads contains, and PostgreSQL uses the exclusion constraint’s index to solve that query efficiently:

```
CREATE TABLE t_price_range (
    id              serial,
    product_name    text,
    price           numeric,
    price_range     daterange
);
```

Range formed
```
SELECT int4range(10, 20); -- 10 is included in the range, while 20 is not.

SELECT '[10, 19]'::int4range, '[10,20)'::int4range; -- different parantrsis but result the same
 int4range | int4range
-----------+-----------
 [10,20)   | [10,20)
 

SELECT daterange('2025-10-04', '2027-05-01');
INSERT INTO t_price_range (product_name, price, price_range)
    VALUES ('Apple', 1.5, '[2022-01-01, 2022-03-03]');
```
#### Querying ranges
* https://www.postgresql.org/docs/12/functions-range.html
```
SELECT 17 <@ '[10, 19]'::int4range;
```