Type Conversion Using CAST and :: operator
```
CAST(date_col AS TEXT)
date_col::text
CAST(val AS INTEGER)
num_val::numeric(10,2)  
```
### boolean
* Use `is` to test against literały ``true,false or null`` rather than `=`
* ``distinct from`` and ``not distinct from`` operators
* Booleans can be aggregated thanks to ``bool_and`` and ``bool_or``.

###  Character and Text 
thattextandvarcharare the same thing as far as PostgreSQL is concerned, andcharacter varyingis an alias forvar-char. When usingvarchar(15)you’re basically telling PostgreSQL to manage a textcolumn with acheckconstraint of 15 characters.  

categories[1] as category, 12 categories[2] as subcategory 13                                       