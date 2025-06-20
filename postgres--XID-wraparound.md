PostgreSQL assigns an identifier (XID) to
each transaction and those are used as the basis for the MVCC
mechanism. We just write into the main data area (or heap) of the table
and each tuple we write has an xmin (the XID that inserted it) and an
xmax (if deleted, the XID that deleted it). 

You can find out the current transaction ID via:
```
SELECT txid_current();
```
XIDs are unsigned 32-bit integers, so they have a range of approximately 4.3 billion values.

