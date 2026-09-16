---
tags:
  - database
  - postgres
---

# Postgres data type denormalized

* Boolean type
* Numeric types
* Character types
* Date/time
* Composite types, array, range. 
* NoSQL data types: hstore, xml, json, and jsonb
* point

PostgreSQL supports Boolean data types. The Boolean type (identified by ``BOOLEAN`` or ``BOOL``), like all data types supported by PostgreSQL, can assume the NULL value. Therefore, a Boolean data type can take the NULL, FALSE, and TRUE values.

```
alter table users add user_on_line boolean;
update users set user_on_line = true where pk=1;
```

#### Numeric data type
* integer or int4 (4-byte integer number).
* bigint or int8 (8-byte integer number).
* real (4-byte variable precision, inexact with 6-decimal-digit precision).
* double precision (8-byte variable precision, inexact with 15-decimal-digit precision).
* numeric (precision, scale), where the precision of a numeric is the total count of significant digits in the whole number, and the scale of a numeric is the count of decimal digits in the fractional part. For example, 5.827 has a precision of 4 and a scale of 3.

```
select 1.123456789::integer as my_field;
1
select 1.123456789::int4 as my_field;
1
select 1.123456789::bigint as my_field;
1
select 1.123456789::int8 as my_field;
1
select 1.123456789::real as my_field;
1.1234568
select 1.123456789::double precision as my_field;
1.12345689
```
perform the sum of the value 0.1 10 times. The correct result would be the number 1.
```
select sum(0.1::real) from generate_series(1,10);
sum
-----------
1.0000001
```
We get the value 1.0000001. This happens due to the intrinsic rounding error in the real data
type, so it is not recommended to use the real data type in fields representing money. The correct
way to make this sum is using the numeric data type.

```
select 1.123456789::numeric(10,1) as my_field;
1.1
select 1.123456789::numeric(10,5) as my_field;
1.12346
select 1.123456789::numeric(10,9) as my_field;
1.123456789
```

```
select 1.123456789::numeric(10,10) as my_field;
ERROR: numeric field overflow
DETAIL: A field with precision 10, scale 10 must round to an absolute
value less than 1.

select 0.123456789::numeric(10,10) as my_field;
0.1234567890

select sum(0.1::numeric(2,2)) from generate_series(1,10);
1.0
```

#### Character data type
* character(n)/char(n) (fixed-length, blank-padded)
* character varying(n)/varchar(n) (variable length with a limit)
* varchar/text (variable unlimited length)

``char(10)`` - char with a fixed length of 10, so even if we insert a string with a shorter length,
the difference between 10 and the number of real characters of the string will be filled with blank
characters.


#### [Date data type](https://github.com/ghdrako/doc_snipets/wiki/postgresql-date-types)
* https://github.com/ghdrako/doc_snipets/wiki/postgresql-date-types
### Array type
* https://github.com/ghdrako/doc_snipets/wiki/postgres-datatype-array
### Range type
* https://www.postgresql.org/docs/current/rangetypes.html
### Composite type
* https://www.postgresql.org/docs/current/rowtypes.html
```
begin;
 create type rate_t as  
( 
 currency text, 
 validity daterange, 
 value numeric 
);
 create table rate of rate_t 
( 
 exclude using gist (currency with =, validity with &&) 
 );
 insert into rate(currency, validity, value) 
 select currency, validity, rate 
   from rates;
commit;
```
In advanced cases is usful build composite types 
* Management ofStored Procedur?API 
* Advanced use cases of array of composite types

### NoSQL data types:
* hstore
* xml
* json/jsonb

#### hstore data type
* https://www.postgresql.org/docs/current/hstore.html

Ograniczenie typu hstore: obsługuje on tylko atrybuty tekstowe.

This data type is used for storing key-value pairs in a single value. Before working with the hstore data type, we need to enable the hstore extension on our server:
```
create extension hstore ;
```

```
create table posts_options as
select p.pk,p.title,hstore(ARRAY['username',u.username,'category',c.
title]) as options
from posts p
inner join users u on p.author=u.pk
left join categories c on p.category=c.pk
order by 1;
```

```
select * from posts_options where options->'category'='Database';
```

```
insert into posts_options (pk,title,options) values (7,'my lastpost','"enabled"=>"false"') ;
```
Example
```
CREATE EXTENSION hstore ;
CREATE TABLE animaux (nom text, caract hstore);
INSERT INTO animaux VALUES ('canari','pattes=>2,vole=>oui');
INSERT INTO animaux VALUES ('loup','pattes=>4,carnivore=>oui');
INSERT INTO animaux VALUES ('carpe','eau=>douce');
CREATE INDEX idx_animaux_donnees ON animaux USING gist (caract);
SELECT *, caract->'pattes' AS nb_pattes FROM animaux WHERE caract@>'carnivore=>oui';
nom | caract | nb_pattes 
------+-----------------------------------+-----------
loup | "pattes"=>"4", "carnivore"=>"oui" | 4 62

# SELECT * FROM animaux ;
nom | caract 
--------+-----------------------------------
canari | "vole"=>"oui", "pattes"=>"2" 
loup | "pattes"=>"4", "carnivore"=>"oui" 
carpe | "eau"=>"douce" 

UPDATE animaux SET caract = caract||'poil=>t'::hstore WHERE nom = 'loup' ;
# SELECT * FROM animaux WHERE caract@>'carnivore=>oui';
nom | caract 
------+--------------------------------------------------
loup | "poil"=>"t", "pattes"=>"4", "carnivore"=>"oui" 

# SELECT hstore_to_matrix(caract) FROM animaux WHERE caract->'vole' = 'oui';
hstore_to_matrix 
-------------------------
{ {vole,oui},{pattes,2} } 
-- na JSON :
# SELECT caract::jsonb FROM animaux WHERE (caract->'pattes')::int > 2;
caract 
 ----------------------------------------------------
{"pattes": "4", "poil": "t", "carnivore": "oui"}
```
Indeksowanie tych pól można przeprowadzić za pomocą różnych typów indeksów. Unikalny indeks jest możliwy tylko w przypadku klasycznego indeksu B-drzewa. Indeksy GIN lub GiST są przydatne do wyszukiwania wartości atrybutu. Indeksy hash są przydatne tylko do wyszukiwania równości pola całkowitego; są jednak bardzo kompaktowe. (Należy pamiętać, że indeksy skrótów są bezużyteczne w wersjach starszych niż PostgreSQL 10).


Jednym ze sposobów zapisu jest wygenerowanie tablicy, co pozwala na przekazanie wszystkich elementów do konstruktora hstore bez konieczności martwienia się o formatowanie ciągu znaków
```
CREATE EXTENSION hstore;
CREATE TABLE stock_denorm 
AS 
SELECT stock.vin_id, 
       stock.nombre, 
       hstore(ARRAY['annee', stock.annee::text, 
                    'recoltant', recoltant.nom, 
                    'appellation',appellation.libelle, 
                    'region',region.libelle, 
                    'type_vin',type_vin.libelle, 
                    'contenance',contenant.contenance::text, 
                    'contenant',contenant.libelle]) AS attributs 
  FROM stock 
  JOIN vin ON (stock.vin_id=vin.id) 
  JOIN recoltant ON (vin.recoltant_id=recoltant.id) 
  JOIN appellation ON (vin.appellation_id=appellation.id)
  JOIN region ON (appellation.region_id=region.id) 
  JOIN type_vin ON (vin.type_vin_id=type_vin.id) 
  JOIN contenant ON (stock.contenant_id=contenant.id);

ANALYZE stock_denorm;
CREATE INDEX idx_stock_denorm on stock_denorm USING gin (attributs );



EXPLAIN (ANALYZE,BUFFERS) 
SELECT * 
FROM stock_denorm 
WHERE attributs @> 'type_vin=>blanc, region=>Alsace, contenant=>bouteille';
QUERY PLAN 
--------------------------------------------------------------------------------
Bitmap Heap Scan on stock_denorm (cost=64.70..374.93 rows=91 width=193) (actual time=64.370..68.526 rows=1680 loops=1) Recheck Cond: (attributs @> '"region"=>"Alsace", "type_vin"=>"blanc", "contenant"=>"bouteille"'::hstore) Heap Blocks: exact=1256 Buffers: shared hit=1353 -> Bitmap Index Scan on idx_stock_denorm (cost=0.00..64.68 rows=91 width=0) (actual time=63.912..63.912 rows=1680 loops=1) Index Cond: (attributs @> '"region"=>"Alsace", "type_vin"=>"blanc", "contenant"=>"bouteille"'::hstore) Buffers: shared hit=97 Planning time: 0.210 ms Execution time: 68.927 ms

```


#### XML data type
 * https://www.postgresql.org/docs/current/datatype-xml.html
 * https://www.postgresql.org/docs/current/functions-xml.html
 * https://docs.postgresql.fr/current/xml‑limits‑conformance.html 
 
Typ xml, domyślnie włączony, weryfikuje, czy wstawiony plik XML jest „poprawnym” dokumentem, czy też stanowi fragment treści („content”). Kodowanie UTF-8 jest obowiązkowe. Istnieją pewne ograniczenia w porównaniu z najnowszymi wersjami standardu, XPath i XQuery8. Przechowywanie odbywa się w postaci tekstu, dlatego korzysta z mechanizmu kompresji TOAST.


Proste porównanie nie jest możliwe, a zatem indeksowanie nie jest możliwe bezpośrednio. Konieczne będzie użycie wyrażenia XPath.

Na przykład: XMLPARSE konwertuje ciąg znaków na dokument XML, natomiast XMLSERIALIZE działa odwrotnie.
```
CREATE TABLE liste_cd (catalogue xml) ;
\d liste_cd 
Table « public.liste_cd » 
Colonne | Type | Collationnement | NULL-able | Par défaut 
-----------+------+-----------------+-----------+------------catalogue | xml | | | 

 INSERT INTO liste_cd SELECT XMLPARSE ( DOCUMENT $$<?xml version="1.0" encoding="UTF-8"?> <CATALOG> <CD> <TITLE>The Times They Are a-Changin'</TITLE> <ARTIST>Bob Dylan</ARTIST> <COUNTRY>USA</COUNTRY> <YEAR>1964</YEAR> </CD> <CD> <TITLE>Olympia 1961</TITLE>
<ARTIST>Jacques Brel</ARTIST> <COUNTRY>France</COUNTRY> <YEAR>1962</YEAR> </CD> </CATALOG> $$ ) ;

--- Noter le $$ pour délimiter une chaîne contenant une apostrophe 

SELECT XMLSERIALIZE (DOCUMENT catalogue AS text) FROM liste_cd;
xmlserialize 
--------------------------------------------------
<?xml version="1.0" encoding="UTF-8"?> + 
<CATALOG> + 
<CD> + 
<TITLE>The Times They Are a-Changin'</TITLE>+ 
<ARTIST>Bob Dylan</ARTIST> + 
<COUNTRY>USA</COUNTRY> + 
<YEAR>1964</YEAR> + 
</CD> + 
<CD> + 
<TITLE>Olympia 1961</TITLE> + 
<ARTIST>Jacques Brel</ARTIST> + 
<COUNTRY>France</COUNTRY> + 
<YEAR>1962</YEAR> + 
</CD> + 
</CATALOG> 
(1 ligne)

```
Dostępny jest również query_to_xml do konwersji wyniku zapytania do XML, xmlagg do agregacji pól XML oraz xpath do wyodrębniania węzłów po wyrażeniu XPath 1.0. 

Uwaga: rozszerzenie xml2 jest przestarzałe i nie powinno być używane w nowych projektach.


The best option when you need to process XML documents might be the XSLT transformation language for XML. PostgreSQL extension PL/XSLT allows writing stored procedurę in this language if you have to deal with XML documents .
```
create extension plxslt;
CREATE OR REPLACE FUNCTION striptags(xml) RETURNS text 
LANGUAGE xslt 
 AS $$<?xml version="1.0"?> 
 <xsl:stylesheet version="1.0" 
 xmlns:xsl="http://www.w3.org/1999/XSL/Transform" 
 xmlns="http://www.w3.org/1999/xhtml" > 

 <xsl:output method="text" omit-xml-declaration="yes"/> 

 <xsl:template match="/"> 
 <xsl:apply-templates/> 
 </xsl:template> 
 </xsl:stylesheet> 1
 $$;
```
Usage
```
create table docs 
 ( 
 id serial primary key, 
 content xml 
 );
insert into docs(content) 
 values ('<?xml version="1.0"?> 
 <html xmlns="http://www.w3.org/1999/xhtml"> 
 <body>hello</body> 
 </html>');
  select id, striptags(content) 14 from docs;
```
#### JSON data type
* https://github.com/ghdrako/doc_snipets/wiki/postgresql-jsonb-json

#### point type
Find out the ten nearest circuits to Paris, France, which is at longi-tude 2.349014 and latitude 48.864716. That’s a kNN search with k = 10:
```
select name, location, country 
 from circuits 
 order by point(lng,lat) <-> point(2.349014, 48.864716) 
 limit 10;

begin;
alter table f1db.circuits add column position point;
update f1db.circuits set position = point(lng,lat);
create index on f1db.circuits using gist(position);
commit;
-- point type use effective GIST index
explain (costs off, buffers, analyze) 
 select name, location, country 
   from circuits 
  order by position <-> point(2.349014, 48.864716) 
  limit 10;
```
By default, the distance operator `<->` is defined only for geometric data types in PostgreSQL. Some extensions such as **pg_trgm** add to that list so that you may bene??t from a kNN index lookup in other situations, such as in queries using thelikeoperator, or even the regular expression operator``~``.

Using ``lateral left`` join lookup kNN search with order by ``... <-> ... limit K``. clause:
The ``<->`` operator computes the distance in between its argument, and by using the ``limit 1`` clause we select the nearest known location