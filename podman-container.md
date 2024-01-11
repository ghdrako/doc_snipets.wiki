Feature | Podman | Docker | Description
------ | ------ | ------- | ------------ 
Support all OCI and Docker images | ✔ | ✔ | Pull & run container images from container registries, ie quay.io, docker.io. 
Launch OCI container engines | ✔ | ✔ | Launch containers runc, crun,kata, gVisor OCI Container engines 
Simple command line interface | ✔ | ✔ | Podman and Docker share the same CLI. 
Integration with systemd | ✔ | ✘ | Podman supports running systemd inside of the container. As well as many systemd features.
Fork/Exec Model | ✔ | ✘ | Container is a child of the command
Fully support user namespace | ✔ | ✘ | Only Podman supports running containers in separate user namespaces. 
Client Server Model | ✔ | ✔ | Docker is a REST API daemon. Podman supports REST API via systemd socket activated service. 
Support docker-compose | ✔ | ✔ | Compose scripts work against both REST APIs. Podman’s works in rootless mode.




```
podman system reset
```
If that did not work, then use the really big hammer:
```
 $ podman system reset
 $ podman system reset     ; yes, twice.
 $ podman system renumber  ; gets rid of ...id already in use by...
```