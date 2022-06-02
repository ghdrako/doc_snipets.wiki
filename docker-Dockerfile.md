#### FROM
```
FROM scratch #  create a new image with no parent image
FROM ubuntu
FROM <image> [AS <name>]
FROM <image>[:<tag>] [AS <name>]
FROM <image>[@<digest>] [AS <name>]
```

#### MAINTAINER
```
MAINTAINER user <user@test.org>
```

#### COPY
COPY <source> <destination>
copy files and directories from your local
host to inside the container.
```
COPY test /newdir/tes
```

#### ADD
The ADD instruction is useful when you’re adding files from remote
URLs or you have compressed files from the local filesystem that need to
be automatically extracted into the container filesystem.

ADD <source> <destination>
```
ADD http://www.mysite.com/file.tar.gz/code/source
ADD https://github.com/gohugoio/hugo/releases/download/v0.88.0/hugo_0.88.0_Linux-64bit.tar.gz /app/ # download compresed file from internet and place in docer in compresed form
ADD hugo_0.88.0_Linux-64bit.tar.gz /app/ # local compresed file is placed in docer uncompressed
```

#### CHOWN
```
ADD --chown=<user>:<group> <source> <destination>
COPY --chown=<user>:<group> <source> <destination>
```
#### Wildcard
```
ADD *.py /apps/
COPY *.py /apps/
```
#### Compare ADD COPY

Source | COPY | ADD
------ | ---- | ----
URL    | NO   | YES
extra features like local-only tar extraction | NO | YES 
regular expression handling | NO |YES

To local files COPY is recommended

#### ENV
sets the environment variables in the container, for
example, setting a log path other than the long one that the Docker
engine sets by default.
```
 ENV log_dir /var/log
```

#### USER
By default, the Docker engine will set the container’s user to root,
which can be harmful.You should set a user ID and username to your container.
```
USER 75 engy
```
#### WORKDIR
 WORKDIR to set your active directory. 
**The paths provided in multiple WORKDIR instructions will concatenate**
```
WORKDIR /var
WORKDIR source    # /var/source
RUN apt-get update
```
```
FROM ubuntu:latest
WORKDIR /usr
WORKDIR src
WORKDIR app
CMD pwd
```

#### VOLUME

VOLUME instruction creates a directory in the image filesystem,
which can later be used for mounting volumes from the Docker host
or the other containers.
```
VOLUME vol
```
#### EXPOSE
This instruction is to make the container port accessible from the
browser, outside the container, so that the world can send requests to
the container services.
* You can specify multiple ports in a single line.
* By default, the Docker engine will assign TCP as your protocol.
```
EXPOSE 8081 80/udp # expose port 8081 as a TCP port and 80 as UDP
```
#### RUN
Use to install any packages as a new layer inside the image during the
build time.
```
FROM ubuntu
RUN apt-get update && apt-get install curl
```

#### CMD
Add a health check to the CMD instruction -  which tells the Docker engine to kill the container with exit
status 1 if the container health fails
```
HEALTHCHECK CMD curl --fail http://localhost/health ||exit 1
```
The CMD syntax uses this form ```[“param”, param”, “param”]``` when used
in conjunction with the ```ENTRYPOINT``` instruction. It should be in
the following form ```CMD [“executable”, "param1”, “param2”…]``` if used
by itself.
```
CMD "echo" "Hello World!"
```

#### Difference CMD RUN
CMD | RUN
--- | ---
CMD is executed when you run a container from your image | RUN instruction is executed during the build time of the image
You can have only one CMD instruction in a Dockerfile. If you add more, only the last one takes effect  | you can have as many RUN instructions as you need in the same Dockerfile

#### ENTRYPOINT
To instantly run an executable command when a container is crafted
from an image, use the ENTRYPOINT instruction.

**ENTRYPOINT overrides the CMD instruction, and CMD’s parameters are used as arguments to ENTRYPOINT.**

```
CMD "This is my container"
ENTRYPOINT echo
```
When you run a container from this image, the Docker engine will
execute it as ENTRYPOINT echo "This is my container" and will
print This is my container

