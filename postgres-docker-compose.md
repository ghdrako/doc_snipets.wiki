```
docker run --name basic-postgres --rm -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres -e PGDATA=/var/lib/postgresql/data/pgdata -v /tmp:/var/lib/postgresql/data -p 5432:5432 -it postgres:14.1-alpine
```
```
docker exec -it basic-postgres /bin/sh
$ psql --username postgres
```


https://github.com/docker-library/docs/tree/master/postgres#initialization-scripts

* for linux
```
mkdir ~/postgres-volume  #A
                    
docker run --name postgres \    #B
    -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=password \    #C
    -p 5432:5432 \    #D
    -v ~/postgres-volume/:/var/lib/postgresql/data \    #E
    -d postgres:latest   #F
```
* for windows (powershell)
```
mkdir ~/postgres-volume  #A
docker run --name postgres `  #A
    -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=password `  #B
    -p 5432:5432 `  #C
    -v ${PWD}/postgres-volume:/var/lib/postgresql/data `  #D
    -d postgres:latest  #E
```

verify
```
$ docker container ls -f name=postgres
$ docker logs postgres
```