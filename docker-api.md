---
tags:
  - containers
  - docker
---

# Docker API

```
curl --unix-socket \
/run/docker.sock http://docker/containers/<container-id>/json|jq
```
[Docker’s Golang SDK](pkg.go.dev/github.com/docker/docker@v20.10.6+incompatible) has extensive documentation. In particular, about [the Go client](pkg.go.dev/github.com/docker/docker@v20.10.6+incompatible/client) 

docs.docker.com/config/containers/start-containers-automatically/#restart-policy-details