### PostgreSQL Notifications LISTEN/NOTIFY
```
yesql# listen channel;
LISTEN

yesql# notify channel, 'foo';
```
NOTIFY
Programming

 Server-side Prepared Statements 

In console:
```
prepare foo as
 select date, shares, trades, dollars
   from factbook
  where date >= $1::date
    and date < $1::date + interval '1 month'
   order by date;

 execute foo('2010-02-01');
```