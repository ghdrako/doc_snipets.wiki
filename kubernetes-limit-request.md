---
tags:
  - containers
  - devops
  - kubernetes
---

# Kubernetes limit request

* https://home.robusta.dev/blog/stop-using-cpu-limits
* https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#how-pods-with-resource-limits-are-run
* https://stackoverflow.com/questions/54099425/pod-cpu-throttling
* https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#how-pods-with-resource-limits-are-run
* https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
* https://itnext.io/cpu-limits-and-requests-in-kubernetes-fa9d55948b7c
Pamięć nie jest kompresowana ale CPU tak. K8 nie przydzieli wiecej CPU niz ustawiony request. W K8 limit nie dziala.