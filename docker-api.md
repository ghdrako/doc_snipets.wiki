curl --unix-socket \
/run/docker.sock http://docker/containers/<container-id>/json|jq