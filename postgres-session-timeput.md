From PostgreSQL v14 on, you can set the [idle_session_timeout](https://www.postgresql.org/docs/14/runtime-config-client.html#GUC-IDLE-SESSION-TIMEOUT) parameter to automatically disconnect client sessions that are idle.




```
alter system set idle_in_transaction_session_timeout='5min';
```

To disable the feature,
```
alter system set idle_in_transaction_session_timeout=0;
```
or
```
SET SESSION idle_in_transaction_session_timeout = 0;
```

```
show idle_in_transaction_session_timeout;
```