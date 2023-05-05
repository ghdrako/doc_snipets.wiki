* https://argo-cd.readthedocs.io/en/stable/
* https://collabnix.com/getting-started-with-argocd-on-docker-desktop/
* https://github.com/argoproj/argocd-example-apps
* The Aplication source doesn't define how to provide the application
  * YAML manifest file,helm harts, and Kustomize overlaysare all supported
* Argo CD aplication sync status uses ``kubectl diff`` to verify that the aplication desired statein the Git source repo meets the curren t state of the running Kubernetes objects
* The aggregated application status as show by ``argocd apps list`` indicates the current state of entire application: if only one component is degraded , the entire application is degraded
* **Project** provides logical gruping of aplication where teams witin organization are isolated from each other by fine tuned access control


Phrases:
* Retrive resource manifest done by argocd-repo-server
* Detect and fix deviation done by argocd-application-controller
* Present the result to the end user done by argocd-server 
