## Docker

In Docker, there are two sets of commands: the old and the new. 
* **The old or the legacy set** is only two levels. The first level is docker, and the second one is the subcommand, as ```docker pull <image name>```.
* **The new and standard one** is three levels. The first level is docker, the second is the object, and the third is the subcommand. Images, containers, networks, nodes, and volumes are examples of Docker objects. In this case, the command to pull an image is ```docker image pull <image name>```
#### Info
```
docker --version
docker version  # more info
docker info     # more more info where is root directory and default registry
```
#### Images
```
docker images
docker images -q # quite display only id images
docker history <image> # lista polecen z Dockerfile ktore utworzyly image
docker history --format "{{.ID}} {{.CreatedBy}} {{.Size}}" ansible
docker rmi -f $(docker images -a -q)  # usuniecie wszystkich obrazow
````
#### Images search
````
docker search python
docker search --filter is-official=true python
docker search --help
wget -q https://registry.hub.docker.com/v1/repositories/debian/tags -O -  | sed -e 's/[][]//g' -e 's/"//g' -e 's/ //g' | tr '}' '\n'  | awk -F: '{print $3}'
````
 #### Port
* -p <container_port>: Publishes the container port to the unused host port
* -p (--publish-all): Publishes all ports exposed by the container to the unused host ports
* -p 8080:80 	Map TCP port 80 in the container to port 8080 on the Docker host.
* -p 192.168.1.100:8080:80 	Map TCP port 80 in the container to port 8080 on the Docker host for connections to host IP 192.168.1.100.
* -p 8080:80/udp 	Map UDP port 80 in the container to port 8080 on the Docker host.
* -p 8080:80/tcp -p 8080:80/udp 	Map TCP port 80 in the container to TCP port 8080 on the Docker host, and map UDP port 80 in the container to UDP port 8080 on the Docker host.

The **EXPOSE** instruction only informs users which ports they should publish (in dockerfile)
```
$ docker port <container>  # show port number assigment
```
### Docker Flow

Repo/Host |   oper          |  Client
-------- | ---------------- | -------
image | --- docker pull ---> | image

pull->build->run
````
docker build -f Dockerfile1 -t api:v1 .
docker run -itd -p 9090:8080 api:v1
docker run -itd --rm -p 9090:8080 api:v1  # -rm remove continer after exit
docker run -itd --rm --name <container_name> -p 9090:8080 api:v1  # -name <container_name> assign name - by defaut random name 
docker exec -it <container hash/name> sh   # start in container another process - in examle comman line sh
docker exec -it <container hash/name> /bin/bash # wystartowanie i uruchomienie powloki w kontenerze -t otwarcie teminala -i interaktywne wprowadzanie polecen
docker attach <container hash/name> # attach to container pocess
CTRL-p CTRL-q #  detach from container and leave it running

docker run <image> python -c 'print("Hello")'
docker run --restart=always redis #  restart policy of always so that if the container exits, Docker will restart it.

curl -k http://localhost:9090/encode?input=test
````


````
docker rename <container id> ansible  # zmiana 
docker inspect
docker inspect | jq keys
docker inspect | jq .[0] | jq keys
docker inspect ansible| jq .[0].ResolvConfPath
````
-------------------
### Filtering
-q | --quite  |show only id container
-l |          | last
-f |          | filter
-a |          | all
````
docker rm $(docker ps -a -l -q -f status=exited) # usun ostatni wylaczony kontener
                                name=python       # kontenery o nazwie python
                                ancestor=python   # kontenery pochodace od image python

docker rm $(docker ps -a -q --filter before=$(docker ps -a -l --format {{.Name}})) # usun wszystkie poza ostatnim

docker ps -a  to to samo co docker container ls -a
````
#### Force
````
-f  # force
docker rmi -f $(docker images -q)  # remove all images

$ docker rm  $(docker ps -a -q -f status=exited)



docker volume create data
docker run --name test123 -v data:/data -d busybox  ping google.com
docker attach --detach_keys="ctrl-a"  test123



docker inspect $(docker ps -a -q --filter ancestor=busybox) |jq .[0].NetworkSettings.IPAddress # show container ip
docker inspect -f '{{.NetworkSettings.IPAddress}}' $(docker ps -a -q --filter ancestor=busybox)
pid =$(docker inspect -f '{{.State.Pid}} <contener>)
strace -p $(pgrep -P $pid)
#aby bylo mozliwe sledzenie wywolan systemowych kontenera z hosta, kontener musi byc urchomiony z opcja --pid=host

docker inspect -f {{.nazwa}} <kontener>  # wyswietlic okreslone pole

````

#### Monitoring
Docker przechowuje strumien standardowego wyjscia i bledow w plikach json /var/lib/docker/<id kontenera>/<id kontenera>_json.log
````
docker logs [OPTIONS] CONTAINER
docker logs 7d6ac83a89a0
docker logs -f 7d6ac83a89a0 # continue streaming the new output from the container’s 
docker logs -t 7d6ac83a89a0 # show timestamps
docker logs -n 10 -n 7d6ac83a89a0 # Number of lines to show from the end of the logs
# docker logs = docker container logs 
docker container logs --since 2020-03-28T15:52:00 nginx-test

docker top nginx-test
docker stats nginx-test

Endpoint /containers/<id kontenera>/stats # dostarcza dane statystyczne o działajacym kontenerze
docker run --name running -d busybox /bin/sh -c 'while true; do echo hello && sleep 1; done'
docker stats running
````
---------------
### Resource limitation
````
docker container run -d --name nginx-test --cpu-shares 512 --memory 128M -p 8080:80 nginx
docker container update --cpu-shares 512 --memory 128M nginx-test  # modify to running container
````
-------------------------
````
for i in {1..5}; do docker container run -d --name nginx$(printf "$i") nginx; done

docker container pause nginx1
docker container unpause nginx1

docker container stop nginx2  # terminate container status=exited
docker container stop -t 60 nginx3 # send SIGTERM wait 60s send SIGKILL
docker container start nginx2 # resume terminated container
docker container restart nginx2 # combine two command stop and start Jest opcja  -t 60 
docker container kill nginx5 # send SIGKILL 
docker container prune # remove all exited containers
docker container rm nginx4 # remove specific container

docker container create --name nginx-test -p 8080:80 nginx # prepare container but not start
docker container port nginx-test # display port maping in container

docker container diff nginx-test # lista plikow zmienianych(C, dodanych(A)

docker export <id contenera> > /home/docker/myimage.tar   # nie jest zapisywana historia warstw i to odchudza kontener
docker export <id contenera> | docer import slim_container
````
----------------------

Warstwy - AUFS limit 42 warstwy

````
cat /home/docker/myimage.tar | docker import - <image name>
````

Zapisywanie zmian w kontenerze jako obraz
````
docker commit <id-contenera> <image-name>
````
URI 
{adres rejestru}/{przestrzen nazw}/{nazwa repozytorium}:{tag}