* https://home.robusta.dev/blog/stop-using-cpu-limits
* https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#how-pods-with-resource-limits-are-run
* https://stackoverflow.com/questions/54099425/pod-cpu-throttling
* https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#how-pods-with-resource-limits-are-run

Pamięć nie jest kompresowana ale CPU tak. K8 nie przydzieli wiecej CPU niz ustawiony request. W K8 limit nie dziala.