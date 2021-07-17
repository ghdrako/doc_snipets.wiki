On Mac and Windows systems, docker-compose is already a part of Docker Desktop. On Linux systems, you need to install the docker-compose CLI tool after installing Docker Engine.
1. Download the binary to /usr/local/bin with the following command in your Terminal:
> sudo curl -L "https://github.com/docker/compose/releases/download/1.25.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose

2. Make the downloaded binary executable with the following command:
> sudo chmod +x /usr/local/bin/docker-compose

3. Test the CLI and installation with the following command in the Terminal on all operating systems:
> docker-compose version

***
````
docker-compose --help
docker-compose up
docker-compose up -d
docker-compose ps
docker-compose down

````

***
Docker Compose works with the docker-compose.yaml and docker-compose.yml file extensions by default.

### Section
* version latest syntax version is 3
* services
* networks
* volumes

### Services
Use Dockerfile
````
version: "3"
services:
  server:
    build:
      context: ./server
      dockerfile: Dockerfile-server
````

Use an image from the Docker registry
````
version: "3"
services:
  server:
    image: nginx
````


### Network
Docker Compose creates a single network by default, and each container connects to this network. In addition, containers can connect to other containers using hostnames. 

docker-compose.yaml file in the webapp folder:
````
version: "3"
services:
  server:
    image: nginx
  db:
    image: postgres
    ports:
      - "8032:5432"
````
docker-compose creates the server and db containers and joins the webapp_default network with the names server and db.

the server container can connect to the database using its container port and hostname as follows: postgres://db:5432. Similarly, the database is reachable from the host machine by host port 8032 as follows: postgres://localhost:8032.

### Volumes
````
version: "3"
services:
  database:
    image: my-db-service
    volumes:
      - data:/database
  backup:
    image: my-backup-service
    volumes:
      - data:/backup
volumes:
  data:
````
docker-compose will create a volume named **data** using the default volume plugin in Docker Engine. This volume will be mounted to the **/database** path of the database container and the **/backup** path of the backup container.