Isolation level | Dirty read | Nonrepeatable read | Phantom read | Serialization anomaly
--------------- | ---------- | ------------------ | ------------ | ---------------------
Read uncommitted | YES | NO | NO | NO
Read committed | YES | NO | NO | NO
Repeatable read | YES | YES | YES | NO
Serializable | YES | YES | YES | YES