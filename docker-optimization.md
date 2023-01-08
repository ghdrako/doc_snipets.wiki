### Flattening Docker images
To flatten a Docker image, follow these series of steps:
1. Run a Docker container with the usual image.
2. Do a docker export of the running container to a .tar file.
3. Do a docker import of the .tar file into another image.
```
$ docker history <your_dockerhub_user>/nginx-hello-world:latest
#  run a Docker image with the latest image
$ docker run -d --name nginx \
<your_dockerhub_user>/nginx-hello-world:latest
# export
$ docker export nginx > nginx-hello-world-flat.tar
# import
cat nginx-hello-world-flat.tar | docker import - \
<your_dockerhub_user>/nginx-hello-world:flat
docker history <your_dockerhub_user>/nginx-hello-world:flat
```