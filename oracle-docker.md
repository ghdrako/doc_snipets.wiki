Oracle Container Registry site at https://container-registry.oracle.com.
```
docker login container-registry.oracle.com
# Docker will ask for a username and password; these are your Oracle SSO credentials.
# Copy the docker pull command from the registry page and paste it into your shell.

 docker pull container-registry.oracle.com/database/enterprise:19.3.0.0
 docker images
```
The image 19.3.0.0 tag is 3GB, but that’s the compressed download size. The proper size of 
the 19c image, 7.87GB.

 In Oracle database images, database configuration and datafiles are located at /opt/
 oracle/oradata. Mapping this directory to the local machine allows the database to 
utilize high-performance storage, external redundancy, and persistence.

 On Linux and Linux guests in Windows WSL environments, the target directory on the 
host must be owned by the oracle user or have permissions that permit the oracle user 
to write the directory.


The Docker daemon runs as root so volumes directory will be owned by root

Database Configuration Assistant ran inside the container as the oracle user,10 
it attempted to write files to directories on the container’s volume. Still, it’s mapped to 
a directory on the local filesystem the oracle user can’t access. Unable to create the 
necessary directories or write files in, DBCA fails.

Option for avoiding this  is adding the oracle user and oinstall group in the Linux system:
```
 sudo groupadd -g 54321 oinstall
 sudo useradd -u 54321 -g oinstall oracle
```
Precreate directories to be mapped to volumes and set their ownership to `oracle:oinstall`:
```
 sudo mkdir -p $HOME/oradata/MYDB
 sudo chown -R oracle:oinstall $HOME/oradata/MYDB
```

```
docker run -d --name MYDB  \
           -p 10000:1521  \
           -v $HOME/oradata/mydb/data:/opt/oracle/oradata \
           -v $HOME/oradata/mydb/diag:/opt/oracle/diag \
           -e ORACLE_SID=MYDB \
           -e ORACLE_PDB=MYPDB \
 oracle/database:19.3.0-ee
```
When running this command on a Linux system or from a Linux shell on a Windows 
WSL host, be sure to create the necessary directories first:
```
 sudo mkdir -p $HOME/oradata/mydb/{data,diag}
 sudo chown -R oracle:oinstall $HOME/oradata/mydb
```

```
 docker logs -f MYDB
```