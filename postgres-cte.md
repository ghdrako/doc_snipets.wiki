
    Queries combined into a cte behave as though they were in a repeatable read transaction block
    Changes made to table rows are not visible to other parts of the cte 
* https://www.depesz.com/2019/02/19/waiting-for-postgresql-12-allow-user-control-of-cte-materialization-and-change-the-default-behavior/
* https://www.postgresql.org/message-id/CAJ2%2BuGUYptunbADng2ywqq_pKuKSFS8aTpoLiLJz-9-qhWqcSw%40mail.gmail.com