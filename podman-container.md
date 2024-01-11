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
Support docker-py | ✔ | ✔ | docker-py python bindings work against both REST APIs. Podman’s works in rootless mode. Podman also supports podman-py, for running advanced features.
Daemon-less | ✔ | ✘ | The Podman command runs like a traditional command line tool. While Docker requires multiple root running daemons.
Support Kubernetes like pods | ✔ | ✘ | Podman supports running multiple containers within the same pod. 
Support Kubernetes yaml | ✔ | ✘ | Podman can launch containers and pods based on Kubernetes yaml. It can also generate Kuberenetes.yaml from running
containers. 
Support docker swarm | ✘ | ✔ | Podman believes the future for orchestrated multi node containers is Kubernetes and does not plan on implementing Swarm.
Customizable registries | ✔ | ✘ | Podman allows you to configure registries for short name expansion. Docker is hard coded to docker.io when you specify a short name.
Customizable defaults | ✔ | ✘ | Podman supports fully customizing all of its defaults including security, namespaces,volumes … 
Mac OS Support | ✔ | ✔ | Podman and Docker support running containers on a Mac via a VM running linux.
Windows Support | ✔ | ✔ | Podman and Docker support running containers on a Windows WSL2 or a VM running linux. 
Linux Support | ✔ | ✔ | Podman and Docker are supported on all major linux distributions. 
Containers aren’t stopped on software upgrade. | ✔ | ✘ | Podman is not required to remain running when containers are running. Since the Docker
daemon is monitoring containers, by default when it stops all containers stop.




```
podman system reset
```
If that did not work, then use the really big hammer:
```
 $ podman system reset
 $ podman system reset     ; yes, twice.
 $ podman system renumber  ; gets rid of ...id already in use by...
```