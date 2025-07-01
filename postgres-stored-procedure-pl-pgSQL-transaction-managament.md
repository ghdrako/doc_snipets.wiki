* https://www.postgresql.fastware.com/postgresql-insider-mgr-sto-prc
* https://www.cybertec-postgresql.com/en/subtransactions-and-performance-in-postgresql/

Use `CALL` to execute the stored procedure.


#### Transaction control
```
CREATE PROCEDURE proc2()
LANGUAGE plpgsql
AS $$
BEGIN
   FOR idx IN 1..100 LOOP
       INSERT INTO my_tbl(col_num) VALUES(idx);
       IF idx % 10 = 0 THEN A
            COMMIT; B
        ELSE
            ROLLBACK; C 
        END IF;
    END LOOP;
END
$$;
```

#### Call (nest) another stored procedure in a stored procedure.
```
CREATE PROCEDURE proc3() LANGUAGE plpgsql AS $$
BEGIN
INSERT INTO my_tbl VALUES(1); A 
 CALL proc4();
INSERT INTO my_tbl VALUES(4); D 
 COMMIT;
END;
$$;
CREATE PROCEDURE proc4() LANGUAGE plpgsql AS $$
BEGIN
INSERT INTO my_tbl VALUES(2); B 
 ROLLBACK;
INSERT INTO my_tbl VALUES(3); C 
END;
$$;
```
![obraz](https://github.com/user-attachments/assets/6ae65eb1-a3e1-468b-af7a-c184b5ec0731)


#### Restrictions on transaction control
COMMIT/ROLLBACK cannot be written between BEGIN and EXCEPTION. Instead, use EXCEPTION to make necessary processing into a subblock from BEGIN to END, and write COMMIT/ROLLBACK outside the subblock.
![obraz](https://github.com/user-attachments/assets/1bf1717d-8107-4dae-aed5-5f79ab895ac4)
