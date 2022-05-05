A Docker volume is the Docker host's directory mounted inside the container. It 
allows the container to write to the host's filesystem as if it were writing to its own.
````
docker volume ls # wyswietlenie wolumenow dostepnych
--volume <host directory>:<target directory>
For windows convert C: -> //c/
docker run -it -v //d/projects/docker/flask/app:/app python:alpine sh
````
Instead of specifying a volume with the -v flag, it's possible to specify it as an 
instruction in the Dockerfile, as in the following example:
```
VOLUME /host_directory
```

-- specify working direcory
````
docker run -it -v //d/projects/docker/flask/app:/app -w  /app python:alpine sh run.sh
docker run -it -v $(pwd):/app -w  /app python:alpine sh run.sh  # dziala z konsoli git-bash
````
````
docker run -it -v $(pwd):/app  --name flask_test -p 9090:8080 -w /app python:alpine sh run.sh  # dziala z konsoli git-bash
curl -v $(docker inspect $(docker ps -a -q -f name=flask_test) {{.NettworkSettings.IPAddress}}):8080
curl -v 127.0.0.1:9090
````

A very common approach to data management with Docker is to introduce 
an additional layer, in the form of data volume containers. A data volume 
container is a Docker container whose only purpose is to declare a 
volume. Then, other containers can use it (with the --volumes-from 
<container> option) instead of declaring the volume directly. Read more 
at https://docs.docker.com/storage/volumes/
