curl --unix-socket \
/run/docker.sock http://docker/containers/<container-id>/json|jq

Docker’s Golang SDK has extensive documentation
(pkg.go.dev/github.com/docker/docker@v20.10.6+incompatible) 

In particular, the docs (pkg.go.dev/github.com/docker/docker@v20.10.6+incompatible/client) about the Go client